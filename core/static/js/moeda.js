document.querySelectorAll('.moeda').forEach(function(campo) {

    function formatar() {
        let valor = campo.value.replace(/\D/g, '');

        campo.value = (Number(valor) / 100).toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }

    campo.addEventListener('input', formatar);

    if (campo.value !== '') {
        campo.value = Number(campo.value.replace(',', '.')).toFixed(2);
        formatar();
    }

    campo.form.addEventListener('submit', function() {
        campo.value = campo.value.replace(/\D/g, '') / 100;
    });

});