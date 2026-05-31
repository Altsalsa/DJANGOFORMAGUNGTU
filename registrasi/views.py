from django.shortcuts import render

def index(request):
    context = {
        'Judul': 'Registrasi Mahasiswa Baru',
    }

    if request.method == 'POST':
        context['data_reg'] = {
            'nama': request.POST.get('nama', ''),
            'email': request.POST.get('email', ''),
            'no_hp': request.POST.get('no_hp', ''),
            'prodi': request.POST.get('prodi', ''),
            'alamat': request.POST.get('alamat', ''),
        }
        
        
        return render(request, 'registrasi/index.html', context)
