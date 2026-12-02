document.querySelectorAll('.moeda').forEach(function(campo) {

    function formatar(valor) {
        return valor.toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }

    // Formata enquanto o usuário digita
    campo.addEventListener('input', function() {
        let valor = campo.value.replace(/\D/g, '');

        campo.value = valor ? formatar(Number(valor) / 100) : '';
    });

    // Formata o valor existente ao editar
    if (campo.value !== '') {
        let valor = Number(campo.value.replace(',', '.'));

        if (Number.isFinite(valor)) {
            campo.value = formatar(valor);
        }
    }

    // Remove a máscara antes de enviar ao Django
    campo.form.addEventListener('submit', function() {
        if (campo.value !== '') {
            campo.value = (
                Number(campo.value.replace(/\D/g, '')) / 100
            ).toFixed(2);
        }
    });

});document.querySelectorAll('.moeda').forEach(function(campo) {

    function formatar(valor) {
        return valor.toLocaleString('pt-BR', {
            style: 'currency',
            currency: 'BRL'
        });
    }

    // Formata enquanto o usuário digita
    campo.addEventListener('input', function() {
        let valor = campo.value.replace(/\D/g, '');

        campo.value = valor ? formatar(Number(valor) / 100) : '';
    });

    // Formata o valor existente ao editar
    if (campo.value !== '') {
        let valor = Number(campo.value.replace(',', '.'));

        if (Number.isFinite(valor)) {
            campo.value = formatar(valor);
        }
    }

    // Remove a máscara antes de enviar ao Django
    campo.form.addEventListener('submit', function() {
        if (campo.value !== '') {
            campo.value = (
                Number(campo.value.replace(/\D/g, '')) / 100
            ).toFixed(2);
        }
    });

});