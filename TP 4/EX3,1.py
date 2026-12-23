service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

print(" Patients du service A :", service_A)

print(" Patients du service B :", service_B)

deux_services = service_A.intersection(service_B)
print(" Patients suivis par les deux services :", deux_services)

uniquement_A = service_A.difference(service_B)
print(" Patients uniquement dans le service A :", uniquement_A)

uniquement_B = service_B.difference(service_A)
print(". Patients uniquement dans le service B :", uniquement_B)

tous_patients = service_A.union(service_B)
print(" Tous les patients :", tous_patients)

print(" Nombre total de patients distincts :", len(tous_patients))


