import subprocess as cmd
print("------PACKAGE INSTALLER------")
print("\n")
print("1 -> İnstall")
print("2 -> Uninstall")
situation = ""
while True:
    option = input("Select Option (1/2): ")
    if option=="1":
        situation="install"
        break
    elif option=="2":
        situation="uninstall"
        break
    else:
        print("lütfen geçerli bir işlem seçiniz!")
package = input("Package : ")

cmd.call(["py", "-m", "pip", situation, package])
print("İşlem Başarılı")
cmd.call("pause", shell=True)
