from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    pesan_terkirim = None

    if request.method == "POST":
        nama = request.form.get("nama", "").strip()
        email = request.form.get("email", "").strip()
        pesan = request.form.get("pesan", "").strip()

        if nama and email and pesan:
            pesan_terkirim = f"Terima kasih, {nama}. Pesan Anda sudah diterima."
        else:
            pesan_terkirim = "Harap isi nama, email, dan pesan terlebih dahulu."

    data_profil = {
        "nama": "Nama Lengkap Anda",
        "jabatan": "Technical Support Fiber Optic",
        "tentang": (
            "Berpengalaman dalam operasional jaringan fiber optic, penanganan gangguan "
            "(fiber cut dan high loss), preventive & corrective maintenance, "
            "pengujian optik, serta koordinasi Change Request (CR) dan pre-alignment."
        ),
        "keahlian": [
            "Fiber Optic Troubleshooting",
            "OTDR, OPM & VFL",
            "Fusion Splicing & Maintenance",
            "Change Request (CR) & Pre-Alignment",
            "Dukungan Layanan B2B / IP",
        ],
        "pengalaman": {
            "peran": "Technician — Fiber Operation",
            "instansi": "PT Indosat Ooredoo Hutchison",
            "durasi": "±4 Tahun",
            "ringkasan": [
                "Melaksanakan preventive dan corrective maintenance jalur fiber optic.",
                "Melakukan troubleshooting gangguan fiber cut, high loss, dan degradasi sinyal.",
                "Berkoordinasi dalam pelaksanaan Change Request (CR) dan dokumentasi hasil ukur.",
            ],
        },
    }

    return render_template(
        "index.html",
        profil=data_profil,
        pesan_terkirim=pesan_terkirim,
    )


if __name__ == "__main__":
    app.run(debug=True)