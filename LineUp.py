from lineUpData import data_pelatih
from lineUpData import data_player1
from lineUpData import data_player2

class lineUp:

    def __init__(self, budget):
        self.budget = budget
        self.coach = []
        self.pemain = []
        self.club_pilih = None
        self.pelatih_pilih = None
        self.pemain1_pilih = None
        self.pemain2_pilih = None

    def info(self):
        print(f"Sisa budget anda: ${self.budget}")

    def info_coach(self):
        print("Pelatih anda saat ini")
        if len(self.coach) > 0:
            for index, item in enumerate(self.coach):
                print(f"{index+1}. {item}")
        else:
            print("Anda saat ini belum memiliki pelatih")


    def info_pemain(self):
        print("Pemain anda saat ini")
        if len(self.pemain) > 0:
            for index, item in enumerate(self.pemain):
                print(f"{index+1}. {item}")
        else:
            print("Pemain anda masih kosong!!")



    def club(self):

        print("1. Liverpool = $20")
        print("2. Real Madrid = $30")
        print("3. Barcelona = $25")
        print("4. Chelsea = $15")

        pilih_club = input("Pilih club yang ingin anda beli: ").upper()

        if pilih_club == 'LIVERPOOL':
            print("\nAnda berhasil membeli club")
            liverpool = 'ALISSON(GK)', 'MOH SALAH(RW)', 'VANDIJK(CB)'
            self.pemain.extend(liverpool)
            harga = 20

        elif pilih_club == 'REAL MADRID':
            print("\nAnda berhasil membeli club")
            real_madrid = 'CORTOIS(GK)', 'KYLIAN MBAPPE(ST)', 'VINICIUS(LW)'
            self.pemain.extend(real_madrid)
            harga = 30

        elif pilih_club == 'BARCELONA':
            print("\nAnda berhasil membeli club")
            barcelona = 'GARCIA(GK)', 'LAMINE YAMAL(RW)', 'RAPINHA(LW)'
            self.pemain.extend(barcelona)
            harga = 25

        elif pilih_club == 'CHELSEA':
            print("\nAnda berhasil membeli club")
            chelsea = 'SANCHEZ(GK)', 'PEDRO(ST)', 'Cole PALMER(CM)'
            self.pemain.extend(chelsea)
            harga = 15

        else:
            print("Pilihan tidak ada, coba ulangi lagi!!!")
            return

        if self.budget >= harga:
            self.budget -= harga
            self.club_pilih = pilih_club
            print("Sisa budget anda: $",self.budget)
        else:
            print("Budget anda tidak mencukupi!!")
            



    def pelatih(self):

        print("1. Jurgen Klopp = $20")
        print("2. Ancelotti = $25")
        print("3. Xabi Alonso = $15")
        print("4. Pep Guardiola = $30")

        pilih_pelatih = input("Pilih pelatih yang ingin anda rekrut: ").upper()

        if pilih_pelatih not in data_pelatih:
            print("Pelatih tidak ada di dalam list!!")
            return
        
        self.coach.append(pilih_pelatih)

        harga_pelatih = data_pelatih[pilih_pelatih]

        if self.budget >= harga_pelatih:
            self.budget -= harga_pelatih
            self.pelatih_pilih = pilih_pelatih
            print(f"Anda berhasil merekrut: {pilih_pelatih}")
        else:
            print("Budget anda tidak mencukupi!!")



    def player1(self):

        while True:
            print("1. Florian Wirtz = $25")
            print("2. Vitinha = $25")
            print("3. Cole Palmer = $15")
            print("4. Bruno Fernandes = $30")

            pilih_player1 = input("Pilih pemain tengah: ").upper()

            if pilih_player1 not in data_player1:
                print("Pemain tidak ada!\n")
                continue

            if any(pilih_player1 in p.upper()
                for p in self.pemain):
                print("Pemain sudah ada di tim!\n")
                continue

            harga = data_player1[pilih_player1]

            if self.budget >= harga:
                self.budget -= harga
                self.pemain1_pilih = pilih_player1
                self.pemain.append(pilih_player1)
                print("Berhasil merekrut!")
                return True
            else:
                print("Budget tidak cukup!")
                return False



    def player2(self):

        while True:

            print("1. Alexander Isak = $25")
            print("2. Kylian Mbappe  = $30")
            print("3. Erling Haaland = $30")
            print("4. Rasmus Hojlund = $15")
            
            pilih_player2 = input("Pilih straiker yang ingin anda rekrut: ").upper()

            if pilih_player2 not in data_player2:
                print("Pemain tersebut tidak ada dalam list!!")
                continue
            
            if any(pilih_player2 in p.upper()
                for p in self.pemain):
                print("Pemain sudah ada di tim!\n")
                continue
            
            harga_player2 = data_player2[pilih_player2]

            if self.budget >= harga_player2:
                self.budget -= harga_player2
                self.pemain2_pilih = pilih_player2
                self.pemain.append(pilih_player2)
                print(f"Anda berhasil merekrut: {pilih_player2}")
                return True
            else:
                print("Budget anda tidak mencukupi!!")
                return False

    def trofi(self):
         
        poin = 0

        if self.club_pilih == 'REAL MADRID':
            poin += 3
        elif self.club_pilih in ['BARCELONA','LIVERPOOL']:
            poin += 2
        elif self.club_pilih == 'CHELSEA':
            poin += 1

        if self.pelatih_pilih == 'PEP GUARDIOLA':
            poin += 3
        elif self.pelatih_pilih in ['JURGEN KLOPP','ANCELOTTI']:
            poin += 2
        elif self.pelatih_pilih == 'XABI ALONSO':
            poin += 1


        if self.pemain1_pilih == 'BRUNO FERNANDES':
            poin += 3
        elif self.pemain1_pilih in ['FLORIAN WIRTZ','VITINHA']:
            poin += 2
        elif self.pemain1_pilih == 'COLE PALMER':
            poin += 1

        if self.pemain2_pilih in ['ERLING HAALAND','KYLIAN MBAPPE']:
            poin += 3
        elif self.pemain2_pilih == 'ALEXANDER ISAK':
            poin += 2
        elif self.pemain2_pilih == 'RASMUS HOJLUND':
            poin += 1
            
        print("\n=== HASIL MUSIM ===")
        if poin >= 9:
            print("🏆 Treble Winner!")
        elif poin >= 7:
            print("🏆 Juara Liga!")
        elif poin >= 5:
            print("🏅 Masuk Liga Champions")
        elif poin >= 3:
            print("Club anda terdegradasi!!")
        else:
            print("Tim masih perlu diperkuat.")


lineUp1 = lineUp(100)

sudah_club = False
sudah_pelatih = False
sudah_center = False
sudah_straiker = False
sudah_trofi = False

while True:
    print("\nMenu:")
    print("1. Lihat Budget")
    print("2. Pelatih saat ini")
    print("3. Pemain saat ini")
    print("4. Pilih Club")
    print("5. Pilih Pelatih")
    print("6. Rekrut Pemain")
    print("7. Lihat Hasil")
    print("8. Keluar")

    pilihan = int(input("Masukan pilihan: "))

    if pilihan == 1:
        lineUp1.info()

    elif pilihan == 2:
        lineUp1.info_coach()

    elif pilihan == 3:
        lineUp1.info_pemain()

    elif pilihan == 4:
        if sudah_club:
            print("Club sudah dipilih!")
        else:
            lineUp1.club()
            sudah_club = True

    elif pilihan == 5:
        if sudah_pelatih:
            print("Pelatih sudah dipilih!")
        else:
            lineUp1.pelatih()
            sudah_pelatih = True

    elif pilihan == 6:
        
        while True:
            print("\nMenu Rekrut Pemain")
            print("1. Pemain Tengah")
            print("2. Striker")
            print("3. Kembali")

            sub = input("Pilih: ")
            
            if sub == "1":
                if sudah_center:
                    print("Pemain sudah di rekrut")
                else:
                    lineUp1.player1()
                    sudah_center = True

            elif sub == "2":
                if sudah_straiker:
                    print("Pemain sudah di rekrut")
                else:
                    lineUp1.player2()
                    sudah_straiker = True

            elif sub == "3":
                break

            else:
                print("Pilihan salah!")


    elif pilihan == 7:
        if sudah_trofi:
            print("Hasil sudah keluar!!")
        else:
            lineUp1.trofi()
            sudah_trofi = True

    elif pilihan == 8:
        break

