@method_decorator(csrf_exempt, name='dispatch')
class AddEspecieView(APIView):
    parser_classes = [
        FormParser,
        MultiPartParser,
        JSONParser
    ]

    def post(self, request, *args, **kwargs):
        try:
            data = request.data

            nombre_cientifico = data.get('nombre_cientifico')
            if not nombre_cientifico:
                return Response({'error': 'El nombre científico es obligatorio'}, status=status.HTTP_400_BAD_REQUEST)

            # Verificar duplicados
            if Especie.objects.filter(nombre_cientifico=nombre_cientifico).exists():
                return Response({'error': 'La especie ya existe'}, status=status.HTTP_400_BAD_REQUEST)

            # FOTO (puede venir o no)
            foto_file = request.FILES.get('foto')
            foto_name = foto_file.name if foto_file else None

            # Crear especie
            especie = Especie(
                nombre_cientifico=nombre_cientifico,
                nombre_comun=data.get('nombre_comun', ''),
                reino=data.get('reino', ''),
                categoria_ods=data.get('categoria_ods', 'Nativa'),
                descripcion=data.get('descripcion', ''),
                estado_conservacion=data.get('estado_conservacion', None),
                foto=foto_name  # ← solo guardamos el nombre en la BD
            )
            especie.save()

            return Response({
                'success': True,
                'message': f"Especie '{especie.nombre_cientifico}' registrada correctamente.",
                'foto': foto_name
            }, status=status.HTTP_201_CREATED)

        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
