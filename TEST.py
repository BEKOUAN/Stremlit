import streamlit as st

st.title('BIENVENUE DANS L' 'APPLICATION DE CALCUL DE L' 'INDICE DE MASSE CORPORELLE')


poids = st.number_input('Veuillez saisir votre poids (Kg)')

format_tail = st.radio('Choix du format de la taille : ', ('centimètre', 'Metres', 'pieds'))

#CALCUL DU BMI
if format_tail == 'Metres':
    taille = st.number_input('Veuillez saisir votre taille en metres: ')
    if taille <= 0:
        st.text("La valeur de la taille doit être supérieur à 0")
    else:
        bmi = poids / (taille)**2
elif format_tail == 'centimètre':
    taille = st.number_input('Veuillez saisir votre taille en centimètres: ')
    if taille <= 0:
        st.text("La valeur de la taille doit être supérieur à 0")
    else:
        bmi = poids / (taille/100)**2
elif format_tail == 'pieds':
    taille = st.number_input('Veuillez saisir votre taille en centimètres: ')
    if taille <= 0:
        st.text("La valeur de la taille doit être supérieur à 0")
    else:
        bmi = poids / (taille / 3.28) ** 2

if (st.button('Calcul de l' 'indice')) :
    st.text('ton incide de masse corporelle est {}.'.format(bmi))

    #VERIFICATION DE LA VALEUR DU BMI
    if (bmi < 16) :
        st.error('Vous êtes extremement maigre')
    elif (bmi >= 16 and bmi < 18.5) :
        st.warning('Vous êtes maigres')
    elif (bmi >= 18.5 and bmi < 25) :
        st.success('Vous êtes en bonne santé')
    elif (bmi >= 25 and bmi < 30) :
        st.warning('Vous êtes gros')
    else:
        st.error('Vous êtes gros')

