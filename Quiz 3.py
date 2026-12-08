
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. PENGATURAN TAMPILAN APLIKASI
# ==========================================

st.set_page_config(
    page_title="Kalkulator Pertidaksamaan",
    page_icon="📐",
    layout="wide"
)

st.title("📐 Kalkulator Pertidaksamaan")
st.write(
    "Aplikasi untuk menyelesaikan pertidaksamaan "
    "linear dan harga mutlak."
)

# ==========================================
# 2. FUNGSI DASAR MATEMATIKA
# ==========================================

OPS = ["<", "<=", ">", ">="]


def cek(kiri, op, kanan):
    """Memeriksa apakah suatu perbandingan benar."""
    if op == "<":
        return kiri < kanan
    if op == "<=":
        return kiri <= kanan
    if op == ">":
        return kiri > kanan
    return kiri >= kanan


def balik_tanda(op):
    """Membalik tanda pertidaksamaan saat dibagi bilangan negatif."""
    return {
        "<": ">",
        "<=": ">=",
        ">": "<",
        ">=": "<="
    }[op]


# ==========================================
# 3. MENYELESAIKAN PERTIDAKSAMAAN LINEAR
# ==========================================

def linear(a, b, op, c):
    """
    Menyelesaikan ax + b (operator) c.

    Hasil berupa kumpulan interval.
    """

    # Kasus khusus: koefisien x adalah nol
    if a == 0:
        if cek(b, op, c):
            return [(-np.inf, np.inf, False, False)]
        return []

    # Pindahkan b ke ruas kanan
    x = (c - b) / a

    # Jika a negatif, tanda pertidaksamaan dibalik
    if a < 0:
        op = balik_tanda(op)

    if op == "<":
        return [(-np.inf, x, False, False)]

    if op == "<=":
        return [(-np.inf, x, False, True)]

    if op == ">":
        return [(x, np.inf, False, False)]

    return [(x, np.inf, True, False)]


# ==========================================
# 4. OPERASI INTERVAL
# ==========================================

def irisan(A, B):
    """Mencari irisan dua kumpulan interval."""
    hasil = []

    for p in A:
        for q in B:

            if p[0] > q[0]:
                lo, lc = p[0], p[2]
            elif p[0] < q[0]:
                lo, lc = q[0], q[2]
            else:
                lo, lc = p[0], p[2] and q[2]

            if p[1] < q[1]:
                hi, rc = p[1], p[3]
            elif p[1] > q[1]:
                hi, rc = q[1], q[3]
            else:
                hi, rc = p[1], p[3] and q[3]

            if lo < hi or (lo == hi and lc and rc):
                hasil.append((lo, hi, lc, rc))

    return hasil


def gabungan(A, B):
    """Menggabungkan dua kumpulan interval."""
    data = sorted(A + B, key=lambda x: x[0])
    hasil = []

    for item in data:
        if not hasil:
            hasil.append(item)
            continue

        p = hasil[-1]
        q = item

        if q[0] < p[1] or (
            q[0] == p[1] and (p[3] or q[2])
        ):
            if q[1] > p[1]:
                hasil[-1] = (p[0], q[1], p[2], q[3])
            elif q[1] == p[1]:
                hasil[-1] = (
                    p[0], p[1], p[2], p[3] or q[3]
                )
        else:
            hasil.append(item)

    return hasil


# ==========================================
# 5. MENYELESAIKAN HARGA MUTLAK
# ==========================================


def mutlak(a, b, op, c):

    # Harga mutlak tidak mungkin negatif
    if c < 0:
        if op in ["<", "<="]:
            return []
        else:
            return [(-np.inf, np.inf, False, False)]

    # Kasus tanda kurang dari atau sama dengan
    if op == "<=":

        A = linear(a, b, ">=", -c)
        B = linear(a, b, "<=", c)

        return irisan(A, B)

    # Kasus tanda kurang dari
    elif op == "<":

        A = linear(a, b, ">", -c)
        B = linear(a, b, "<", c)

        return irisan(A, B)

    # Kasus tanda lebih dari atau sama dengan
    elif op == ">=":

        A = linear(a, b, "<=", -c)
        B = linear(a, b, ">=", c)

        return gabungan(A, B)

    # Kasus tanda lebih dari
    else:

        A = linear(a, b, "<", -c)
        B = linear(a, b, ">", c)

        return gabungan(A, B)



# ==========================================
# 6. MENGUBAH INTERVAL MENJADI NOTASI HP
# ==========================================

def angka(x):
    """Mengubah angka menjadi teks yang mudah dibaca."""
    if np.isinf(x):
        return "∞"

    if float(x).is_integer():
        return str(int(x))

    return f"{x:.3f}".rstrip("0").rstrip(".")


def format_hp(hasil):
    """Menampilkan hasil dalam notasi interval."""

    if not hasil:
        return "∅"

    if len(hasil) == 1:
        p = hasil[0]

        if p[0] == -np.inf and p[1] == np.inf:
            return "ℝ"

    bagian = []

    for lo, hi, lc, rc in hasil:

        kiri = "[" if lc else "("
        kanan = "]" if rc else ")"

        bagian.append(
            f"{kiri}{angka(lo)}, {angka(hi)}{kanan}"
        )

    return " ∪ ".join(bagian)


# ==========================================
# 7. MEMBUAT GRAFIK
# ==========================================

def buat_grafik(a, b, c, hasil, jenis):

    akar = -b / a if a != 0 else 0

    batas = [akar, 0]

    for lo, hi, _, _ in hasil:
        if np.isfinite(lo):
            batas.append(lo)
        if np.isfinite(hi):
            batas.append(hi)

    xmin = min(batas) - 5
    xmax = max(batas) + 5

    x = np.linspace(xmin, xmax, 500)

    if jenis == "Harga Mutlak":
        y = np.abs(a * x + b)
        label = "|ax+b|"
    else:
        y = a * x + b
        label = "ax+b"

    fig, ax = plt.subplots(figsize=(9, 4))

    ax.plot(x, y, label=label)
    ax.axhline(c, color="red", linestyle="--",
               label=f"y = {c}")

    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)

    # Memberikan arsiran pada daerah HP
    for lo, hi, _, _ in hasil:
        ax.axvspan(
            max(lo, xmin),
            min(hi, xmax),
            alpha=0.2,
            color="green"
        )

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Grafik Pertidaksamaan")
    ax.grid(True)
    ax.legend()

    return fig


# ==========================================
# 8. MEMBUAT GARIS BILANGAN
# ==========================================


def buat_garis_bilangan(hasil):

    fig, ax = plt.subplots(figsize=(9, 2))

    batas = [0]

    for lo, hi, _, _ in hasil:
        if np.isfinite(lo):
            batas.append(lo)
        if np.isfinite(hi):
            batas.append(hi)

    xmin = min(batas) - 3
    xmax = max(batas) + 3

    # Membuat garis bilangan utama
    ax.axhline(0, color="black", linewidth=1.5)

    for lo, hi, lc, rc in hasil:

        kiri = max(lo, xmin)
        kanan = min(hi, xmax)

        # Memberikan arsiran pada daerah penyelesaian
        ax.fill_betweenx(
            [-0.2, 0.2],
            kiri,
            kanan,
            facecolor="lightgreen",
            edgecolor="green",
            hatch="////",
            alpha=0.5
        )

        # Membuat garis daerah penyelesaian
        ax.plot(
            [kiri, kanan],
            [0, 0],
            color="green",
            linewidth=2
        )

        # Membuat bulatan pada batas kiri
        if np.isfinite(lo):
            ax.scatter(
                lo, 0,
                s=100,
                facecolors="green" if lc else "white",
                edgecolors="green",
                linewidths=1.5,
                zorder=3
            )

        # Membuat bulatan pada batas kanan
        if np.isfinite(hi):
            ax.scatter(
                hi, 0,
                s=100,
                facecolors="green" if rc else "white",
                edgecolors="green",
                linewidths=1.5,
                zorder=3
            )

    ax.set_xlim(xmin, xmax)
    ax.set_ylim(-0.5, 0.5)
    ax.set_yticks([])
    ax.set_xlabel("Garis Bilangan")
    ax.grid(axis="x")

    return fig


# ==========================================
# 9. INPUT PENGGUNA
# ==========================================

st.header("Input Pertidaksamaan")

jenis = st.radio(
    "Pilih jenis pertidaksamaan:",
    ["Linear", "Harga Mutlak"],
    horizontal=True
)

col1, col2, col3 = st.columns(3)

with col1:
    a = st.number_input("Nilai a", value=3.0)

with col2:
    b = st.number_input("Nilai b", value=-2.0)

with col3:
    c = st.number_input("Nilai c", value=4.0)

op = st.selectbox(
    "Pilih tanda pertidaksamaan:",
    OPS,
    index=3
)

if st.button("Hitung Penyelesaian", type="primary"):

    # ======================================
    # 10. PROSES PERHITUNGAN DAN HASIL
    # ======================================

    if jenis == "Linear":
        hasil = linear(a, b, op, c)
    else:
        hasil = mutlak(a, b, op, c)

    st.divider()
    st.header("Hasil Penyelesaian")

    if jenis == "Linear":
        st.latex(
            f"{a}x + ({b}) {op} {c}"
        )
    else:
        st.latex(
            f"|{a}x + ({b})| {op} {c}"
        )

    # Menampilkan langkah penyelesaian
    st.subheader("Langkah Penyelesaian")

    if jenis == "Linear":

        if a == 0:
            st.write(f"Karena a = 0, pertidaksamaan menjadi:")
            st.latex(f"{b} {op} {c}")
            st.write("Periksa apakah pernyataan tersebut benar.")

        else:
            st.write("1. Pindahkan konstanta b ke ruas kanan.")
            st.latex(f"{a}x {op} {c-b}")

            st.write("2. Bagi kedua ruas dengan koefisien a.")

            if a < 0:
                st.write(
                    "3. Karena dibagi bilangan negatif, "
                    "tanda pertidaksamaan dibalik."
                )

            st.latex(f"x = {angka((c-b)/a)}")

    else:

        st.write(
            "1. Harga mutlak dibagi menjadi dua kasus."
        )

        if op in ["<", "<="]:
            tanda1 = ">" if op == "<" else ">="
            tanda2 = "<" if op == "<" else "<="

            st.latex(
                f"-({c}) {tanda1} {a}x+({b}) "
                f"{tanda2} {c}"
            )

            st.write(
                "2. Kedua pertidaksamaan diselesaikan "
                "secara terpisah."
            )

            st.write(
                "3. Hasil kedua kasus dicari irisannya."
            )

        else:
            tanda1 = "<" if op == ">" else "<="
            tanda2 = ">" if op == ">" else ">="

            st.latex(
                f"{a}x+({b}) {tanda1} -({c})"
            )
            st.latex(
                f"{a}x+({b}) {tanda2} {c}"
            )

            st.write(
                "2. Kedua pertidaksamaan diselesaikan "
                "secara terpisah."
            )

            st.write(
                "3. Hasil kedua kasus digabungkan."
            )

    # ======================================
    # 11. TAMPILAN TIGA BENTUK HASIL
    # ======================================

    st.divider()
    st.subheader("1. Himpunan Penyelesaian (HP)")

    st.success(f"HP = {format_hp(hasil)}")

    st.subheader("2. Grafik")

    st.pyplot(
        buat_grafik(a, b, c, hasil, jenis)
    )

    st.subheader("3. Garis Bilangan")

    st.pyplot(
        buat_garis_bilangan(hasil)
    )

    st.caption(
        "Daerah hijau menunjukkan himpunan penyelesaian. "
        "Bulatan penuh berarti batas termasuk, "
        "sedangkan bulatan kosong berarti batas tidak termasuk."
    )
