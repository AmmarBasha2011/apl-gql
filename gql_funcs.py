"""مولّد تلقائياً — مكتبة gql لـ APL.

عميل GraphQL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GQL_FUNCS = {
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_IAM_اوثينتيكاتيون": "gql.transport.appsync_auth.AppSyncIAMAuthentication",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_IAM_اوثينتيكاتيون_جلب_هيديرس": "gql.transport.appsync_auth.AppSyncIAMAuthentication.get_headers",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_JWT_اوثينتيكاتيون": "gql.transport.appsync_auth.AppSyncJWTAuthentication",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_JWT_اوثينتيكاتيون_جلب_هيديرس": "gql.transport.appsync_auth.AppSyncJWTAuthentication.get_headers",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_ابي_مفتاح_اوثينتيكاتيون": "gql.transport.appsync_auth.AppSyncApiKeyAuthentication",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_ابي_مفتاح_اوثينتيكاتيون_جلب_هيديرس": "gql.transport.appsync_auth.AppSyncApiKeyAuthentication.get_headers",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_اوثينتيكاتيون": "gql.transport.appsync_auth.AppSyncAuthentication",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_اوثينتيكاتيون_جلب_اوث_ورل": "gql.transport.appsync_auth.AppSyncAuthentication.get_auth_url",
    "جي_كيو_إل_ترانسبورت_ابسينك_اوث_اب_تزامن_اوثينتيكاتيون_جلب_هيديرس": "gql.transport.appsync_auth.AppSyncAuthentication.get_headers",
    "جي_كيو_إل_ترانسبورت_ابسينك_ويبسوكيتس_اب_تزامن_ويبسوكيتس_ترانسبورت": "gql.transport.appsync_websockets.AppSyncWebsocketsTransport",
    "جي_كيو_إل_ترانسبورت_ابسينك_ويبسوكيتس_اب_تزامن_ويبسوكيتس_ترانسبورت_سوبسكريب": "gql.transport.appsync_websockets.AppSyncWebsocketsTransport.subscribe",
    "جي_كيو_إل_ترانسبورت_ابسينك_ويبسوكيتس_اب_تزامن_ويبسوكيتس_ترانسبورت_يكسيكوت": "gql.transport.appsync_websockets.AppSyncWebsocketsTransport.execute",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت": "gql.transport.async_transport.AsyncTransport",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت_أغلق": "gql.transport.async_transport.AsyncTransport.close",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت_سوبسكريب": "gql.transport.async_transport.AsyncTransport.subscribe",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت_كونيكت": "gql.transport.async_transport.AsyncTransport.connect",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت_يكسيكوت": "gql.transport.async_transport.AsyncTransport.execute",
    "جي_كيو_إل_ترانسبورت_اسينك_ترانسبورت_اسينك_ترانسبورت_يكسيكوت_باتش": "gql.transport.async_transport.AsyncTransport.execute_batch",
    "جي_كيو_إل_ترانسبورت_ترانسبورت_ترانسبورت": "gql.transport.transport.Transport",
    "جي_كيو_إل_ترانسبورت_ترانسبورت_ترانسبورت_أغلق": "gql.transport.transport.Transport.close",
    "جي_كيو_إل_ترانسبورت_ترانسبورت_ترانسبورت_كونيكت": "gql.transport.transport.Transport.connect",
    "جي_كيو_إل_ترانسبورت_ترانسبورت_ترانسبورت_يكسيكوت": "gql.transport.transport.Transport.execute",
    "جي_كيو_إل_ترانسبورت_ترانسبورت_ترانسبورت_يكسيكوت_باتش": "gql.transport.transport.Transport.execute_batch",
    "جي_كيو_إل_ترانسبورت_ريكويستس_ريكويستس_HTTP_ترانسبورت": "gql.transport.requests.RequestsHTTPTransport",
    "جي_كيو_إل_ترانسبورت_ريكويستس_ريكويستس_HTTP_ترانسبورت_أغلق": "gql.transport.requests.RequestsHTTPTransport.close",
    "جي_كيو_إل_ترانسبورت_ريكويستس_ريكويستس_HTTP_ترانسبورت_كونيكت": "gql.transport.requests.RequestsHTTPTransport.connect",
    "جي_كيو_إل_ترانسبورت_ريكويستس_ريكويستس_HTTP_ترانسبورت_يكسيكوت": "gql.transport.requests.RequestsHTTPTransport.execute",
    "جي_كيو_إل_ترانسبورت_ريكويستس_ريكويستس_HTTP_ترانسبورت_يكسيكوت_باتش": "gql.transport.requests.RequestsHTTPTransport.execute_batch",
    "جي_كيو_إل_ترانسبورت_فوينيكس_تشانيل_ويبسوكيتس_سوبسكريبتيون": "gql.transport.phoenix_channel_websockets.Subscription",
    "جي_كيو_إل_ترانسبورت_فوينيكس_تشانيل_ويبسوكيتس_فوينيكس_تشانيل_ويبسوكيتس_ترانسبورت": "gql.transport.phoenix_channel_websockets.PhoenixChannelWebsocketsTransport",
    "جي_كيو_إل_ترانسبورت_كومون_أساس_سوبسكريبتيون_ترانسبورت_أساس": "gql.transport.common.base.SubscriptionTransportBase",
    "جي_كيو_إل_ترانسبورت_كومون_أساس_سوبسكريبتيون_ترانسبورت_أساس_أغلق": "gql.transport.common.base.SubscriptionTransportBase.close",
    "جي_كيو_إل_ترانسبورت_كومون_أساس_سوبسكريبتيون_ترانسبورت_أساس_انتظار_كلوسيد": "gql.transport.common.base.SubscriptionTransportBase.wait_closed",
    "جي_كيو_إل_ترانسبورت_كومون_أساس_سوبسكريبتيون_ترانسبورت_أساس_كونيكت": "gql.transport.common.base.SubscriptionTransportBase.connect",
    "جي_كيو_إل_ترانسبورت_كومون_أساس_سوبسكريبتيون_ترانسبورت_أساس_يكسيكوت": "gql.transport.common.base.SubscriptionTransportBase.execute",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_كونيكتيون_ادابتير_كونيكتيون": "gql.transport.common.adapters.connection.AdapterConnection",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_كونيكتيون_ادابتير_كونيكتيون_أغلق": "gql.transport.common.adapters.connection.AdapterConnection.close",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_كونيكتيون_ادابتير_كونيكتيون_ريسيف": "gql.transport.common.adapters.connection.AdapterConnection.receive",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_كونيكتيون_ادابتير_كونيكتيون_سيند": "gql.transport.common.adapters.connection.AdapterConnection.send",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_كونيكتيون_ادابتير_كونيكتيون_كونيكت": "gql.transport.common.adapters.connection.AdapterConnection.connect",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_ويبسوكيتس_ويب_سوكيتس_ادابتير": "gql.transport.common.adapters.websockets.WebSocketsAdapter",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_ويبسوكيتس_ويب_سوكيتس_ادابتير_أغلق": "gql.transport.common.adapters.websockets.WebSocketsAdapter.close",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_ويبسوكيتس_ويب_سوكيتس_ادابتير_ريسيف": "gql.transport.common.adapters.websockets.WebSocketsAdapter.receive",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_ويبسوكيتس_ويب_سوكيتس_ادابتير_سيند": "gql.transport.common.adapters.websockets.WebSocketsAdapter.send",
    "جي_كيو_إل_ترانسبورت_كومون_ادابتيرس_ويبسوكيتس_ويب_سوكيتس_ادابتير_كونيكت": "gql.transport.common.adapters.websockets.WebSocketsAdapter.connect",
    "جي_كيو_إل_ترانسبورت_كومون_باتش_جلب_باتش_يكسيكوتيون_نتيجة_قائمة": "gql.transport.common.batch.get_batch_execution_result_list",
    "جي_كيو_إل_ترانسبورت_كومون_ليستينير_كويوي_ليستينير_كويوي": "gql.transport.common.listener_queue.ListenerQueue",
    "جي_كيو_إل_ترانسبورت_كومون_ليستينير_كويوي_ليستينير_كويوي_بوت": "gql.transport.common.listener_queue.ListenerQueue.put",
    "جي_كيو_إل_ترانسبورت_كومون_ليستينير_كويوي_ليستينير_كويوي_جلب": "gql.transport.common.listener_queue.ListenerQueue.get",
    "جي_كيو_إل_ترانسبورت_كومون_ليستينير_كويوي_ليستينير_كويوي_ضبط_استثناء": "gql.transport.common.listener_queue.ListenerQueue.set_exception",
    "جي_كيو_إل_ترانسبورت_لوكال_ستشيما_لوكال_ستشيما_ترانسبورت": "gql.transport.local_schema.LocalSchemaTransport",
    "جي_كيو_إل_ترانسبورت_لوكال_ستشيما_لوكال_ستشيما_ترانسبورت_أغلق": "gql.transport.local_schema.LocalSchemaTransport.close",
    "جي_كيو_إل_ترانسبورت_لوكال_ستشيما_لوكال_ستشيما_ترانسبورت_سوبسكريب": "gql.transport.local_schema.LocalSchemaTransport.subscribe",
    "جي_كيو_إل_ترانسبورت_لوكال_ستشيما_لوكال_ستشيما_ترانسبورت_كونيكت": "gql.transport.local_schema.LocalSchemaTransport.connect",
    "جي_كيو_إل_ترانسبورت_لوكال_ستشيما_لوكال_ستشيما_ترانسبورت_يكسيكوت": "gql.transport.local_schema.LocalSchemaTransport.execute",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_أغلق_فيليس": "gql.transport.file_upload.close_files",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_افتح_فيليس": "gql.transport.file_upload.open_files",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_ملف_فار": "gql.transport.file_upload.FileVar",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_ملف_فار_أغلق_ملف": "gql.transport.file_upload.FileVar.close_file",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_ملف_فار_افتح_ملف": "gql.transport.file_upload.FileVar.open_file",
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_يكستراكت_فيليس": "gql.transport.file_upload.extract_files",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_بروتوكول_ويبسوكيتس_بروتوكول_ترانسبورت_أساس": "gql.transport.websockets_protocol.WebsocketsProtocolTransportBase",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_بروتوكول_ويبسوكيتس_بروتوكول_ترانسبورت_أساس_سيند_بونج": "gql.transport.websockets_protocol.WebsocketsProtocolTransportBase.send_pong",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_بروتوكول_ويبسوكيتس_بروتوكول_ترانسبورت_أساس_سيند_بينج": "gql.transport.websockets_protocol.WebsocketsProtocolTransportBase.send_ping",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_ويبسوكيتس_ترانسبورت": "gql.transport.websockets.WebsocketsTransport",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_الريدي_كونيكتيد": "gql.transport.exceptions.TransportAlreadyConnected",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_بروتوكول_خطأ": "gql.transport.exceptions.TransportProtocolError",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_خطأ": "gql.transport.exceptions.TransportError",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_سيرفير_خطأ": "gql.transport.exceptions.TransportServerError",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_كلوسيد": "gql.transport.exceptions.TransportClosed",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_كونيكتيون_فيليد": "gql.transport.exceptions.TransportConnectionFailed",
    "جي_كيو_إل_ترانسبورت_يكسيبتيونس_ترانسبورت_كويري_خطأ": "gql.transport.exceptions.TransportQueryError",
    "جي_كيو_إل_جرافقل_ريكويست_جراف_QL_ريكويست": "gql.graphql_request.GraphQLRequest",
    "جي_كيو_إل_جرافقل_ريكويست_جراف_QL_ريكويست_سيرياليز_فاريابل_قيم": "gql.graphql_request.GraphQLRequest.serialize_variable_values",
    "جي_كيو_إل_جرافقل_ريكويست_سوبورت_ديبريكاتيد_ريكويست": "gql.graphql_request.support_deprecated_request",
    "جي_كيو_إل_دسل_DSL_روت_فيلد_سيليكتور": "gql.dsl.DSLRootFieldSelector",
    "جي_كيو_إل_دسل_DSL_روت_فيلد_سيليكتور_يس_فاليد_فيلد": "gql.dsl.DSLRootFieldSelector.is_valid_field",
    "جي_كيو_إل_دسل_DSL_ستشيما": "gql.dsl.DSLSchema",
    "جي_كيو_إل_دسل_DSL_سوبسكريبتيون": "gql.dsl.DSLSubscription",
    "جي_كيو_إل_دسل_DSL_سيليكتابل": "gql.dsl.DSLSelectable",
    "جي_كيو_إل_دسل_DSL_سيليكتابل_جلب_الياسيد_فيلدس": "gql.dsl.DSLSelectable.get_aliased_fields",
    "جي_كيو_إل_دسل_DSL_سيليكتابل_ويث_الياس": "gql.dsl.DSLSelectableWithAlias",
    "جي_كيو_إل_دسل_DSL_سيليكتابل_ويث_الياس_الياس": "gql.dsl.DSLSelectableWithAlias.alias",
    "جي_كيو_إل_دسل_DSL_سيليكتور": "gql.dsl.DSLSelector",
    "جي_كيو_إل_دسل_DSL_سيليكتور_سيليكت": "gql.dsl.DSLSelector.select",
    "جي_كيو_إل_دسل_DSL_سيليكتور_يس_فاليد_فيلد": "gql.dsl.DSLSelector.is_valid_field",
    "جي_كيو_إل_دسل_DSL_فاريابل": "gql.dsl.DSLVariable",
    "جي_كيو_إل_دسل_DSL_فاريابل_إلى_است_نوع": "gql.dsl.DSLVariable.to_ast_type",
    "جي_كيو_إل_دسل_DSL_فاريابل_افتراضي": "gql.dsl.DSLVariable.default",
    "جي_كيو_إل_دسل_DSL_فاريابل_ديفينيتيونس": "gql.dsl.DSLVariableDefinitions",
    "جي_كيو_إل_دسل_DSL_فاريابل_ديفينيتيونس_جلب_است_ديفينيتيونس": "gql.dsl.DSLVariableDefinitions.get_ast_definitions",
    "جي_كيو_إل_دسل_DSL_فاريابل_ضبط_نوع": "gql.dsl.DSLVariable.set_type",
    "جي_كيو_إل_دسل_DSL_فراجمينت": "gql.dsl.DSLFragment",
    "جي_كيو_إل_دسل_DSL_فراجمينت_سيليكت": "gql.dsl.DSLFragment.select",
    "جي_كيو_إل_دسل_DSL_فراجمينت_سيليكتور": "gql.dsl.DSLFragmentSelector",
    "جي_كيو_إل_دسل_DSL_فراجمينت_سيليكتور_يس_فاليد_فيلد": "gql.dsl.DSLFragmentSelector.is_valid_field",
    "جي_كيو_إل_دسل_DSL_فراجمينت_عند": "gql.dsl.DSLFragment.on",
    "جي_كيو_إل_دسل_DSL_فيلد": "gql.dsl.DSLField",
    "جي_كيو_إل_دسل_DSL_فيلد_ارجس": "gql.dsl.DSLField.args",
    "جي_كيو_إل_دسل_DSL_فيلد_سيليكت": "gql.dsl.DSLField.select",
    "جي_كيو_إل_دسل_DSL_فيلد_سيليكتور": "gql.dsl.DSLFieldSelector",
    "جي_كيو_إل_دسل_DSL_فيلد_سيليكتور_يس_فاليد_فيلد": "gql.dsl.DSLFieldSelector.is_valid_field",
    "جي_كيو_إل_دسل_DSL_كويري": "gql.dsl.DSLQuery",
    "جي_كيو_إل_دسل_DSL_موتاتيون": "gql.dsl.DSLMutation",
    "جي_كيو_إل_دسل_DSL_ميتا_فيلد": "gql.dsl.DSLMetaField",
    "جي_كيو_إل_دسل_DSL_نوع": "gql.dsl.DSLType",
    "جي_كيو_إل_دسل_DSL_وبيراتيون": "gql.dsl.DSLOperation",
    "جي_كيو_إل_دسل_DSL_يكسيكوتابل": "gql.dsl.DSLExecutable",
    "جي_كيو_إل_دسل_DSL_ينلين_فراجمينت": "gql.dsl.DSLInlineFragment",
    "جي_كيو_إل_دسل_DSL_ينلين_فراجمينت_سيليكت": "gql.dsl.DSLInlineFragment.select",
    "جي_كيو_إل_دسل_DSL_ينلين_فراجمينت_عند": "gql.dsl.DSLInlineFragment.on",
    "جي_كيو_إل_دسل_است_فروم_سيرياليزيد_قيمة_ونتيبيد": "gql.dsl.ast_from_serialized_value_untyped",
    "جي_كيو_إل_دسل_است_فروم_قيمة": "gql.dsl.ast_from_value",
    "جي_كيو_إل_دسل_دسل_جقل": "gql.dsl.dsl_gql",
    "جي_كيو_إل_كلي_اوتوديتيكت_ترانسبورت": "gql.cli.autodetect_transport",
    "جي_كيو_إل_كلي_بوسيتيف_صحيح_ور_لاشيء": "gql.cli.positive_int_or_none",
    "جي_كيو_إل_كلي_جقل_كلي": "gql.cli.gql_cli",
    "جي_كيو_إل_كلي_جلب_بارسير": "gql.cli.get_parser",
    "جي_كيو_إل_كلي_جلب_ترانسبورت": "gql.cli.get_transport",
    "جي_كيو_إل_كلي_جلب_ترانسبورت_ارجس": "gql.cli.get_transport_args",
    "جي_كيو_إل_كلي_جلب_يكسيكوت_ارجس": "gql.cli.get_execute_args",
    "جي_كيو_إل_كلي_جلب_ينتروسبيكتيون_ارجس": "gql.cli.get_introspection_args",
    "جي_كيو_إل_كلي_مين": "gql.cli.main",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون": "gql.client.AsyncClientSession",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_أغلق": "gql.client.AsyncClientSession.close",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_سوبسكريب": "gql.client.AsyncClientSession.subscribe",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_فيتش_ستشيما": "gql.client.AsyncClientSession.fetch_schema",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_كونيكت": "gql.client.AsyncClientSession.connect",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_يكسيكوت": "gql.client.AsyncClientSession.execute",
    "جي_كيو_إل_كلينت_اسينك_كلينت_سيسيون_يكسيكوت_باتش": "gql.client.AsyncClientSession.execute_batch",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون": "gql.client.SyncClientSession",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون_أغلق": "gql.client.SyncClientSession.close",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون_فيتش_ستشيما": "gql.client.SyncClientSession.fetch_schema",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون_كونيكت": "gql.client.SyncClientSession.connect",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون_يكسيكوت": "gql.client.SyncClientSession.execute",
    "جي_كيو_إل_كلينت_تزامن_كلينت_سيسيون_يكسيكوت_باتش": "gql.client.SyncClientSession.execute_batch",
    "جي_كيو_إل_كلينت_ريكونيكتينج_اسينك_كلينت_سيسيون": "gql.client.ReconnectingAsyncClientSession",
    "جي_كيو_إل_كلينت_ريكونيكتينج_اسينك_كلينت_سيسيون_أغلق": "gql.client.ReconnectingAsyncClientSession.close",
    "جي_كيو_إل_كلينت_ريكونيكتينج_اسينك_كلينت_سيسيون_إيقاف_كونيكتينج_تاسك": "gql.client.ReconnectingAsyncClientSession.stop_connecting_task",
    "جي_كيو_إل_كلينت_ريكونيكتينج_اسينك_كلينت_سيسيون_بدء_كونيكتينج_تاسك": "gql.client.ReconnectingAsyncClientSession.start_connecting_task",
    "جي_كيو_إل_كلينت_ريكونيكتينج_اسينك_كلينت_سيسيون_كونيكت": "gql.client.ReconnectingAsyncClientSession.connect",
    "جي_كيو_إل_كلينت_كلينت": "gql.client.Client",
    "جي_كيو_إل_كلينت_كلينت_أغلق_اسينك": "gql.client.Client.close_async",
    "جي_كيو_إل_كلينت_كلينت_أغلق_تزامن": "gql.client.Client.close_sync",
    "جي_كيو_إل_كلينت_كلينت_سوبسكريب": "gql.client.Client.subscribe",
    "جي_كيو_إل_كلينت_كلينت_سوبسكريب_اسينك": "gql.client.Client.subscribe_async",
    "جي_كيو_إل_كلينت_كلينت_فاليدات": "gql.client.Client.validate",
    "جي_كيو_إل_كلينت_كلينت_كونيكت_اسينك": "gql.client.Client.connect_async",
    "جي_كيو_إل_كلينت_كلينت_كونيكت_تزامن": "gql.client.Client.connect_sync",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت": "gql.client.Client.execute",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت_اسينك": "gql.client.Client.execute_async",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت_باتش": "gql.client.Client.execute_batch",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت_باتش_اسينك": "gql.client.Client.execute_batch_async",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت_باتش_تزامن": "gql.client.Client.execute_batch_sync",
    "جي_كيو_إل_كلينت_كلينت_يكسيكوت_تزامن": "gql.client.Client.execute_sync",
    "جي_كيو_إل_وتيلس_إلى_كاميل_كاس": "gql.utils.to_camel_case",
    "جي_كيو_إل_وتيلس_نص_أول_يليمينت": "gql.utils.str_first_element",
}

GQL_CONSTS = {
    "جي_كيو_إل_ترانسبورت_ملف_وبلود_FILE_وبلود_DOCS": "gql.transport.file_upload.FILE_UPLOAD_DOCS",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_بروتوكول_ويبسوكيتس_بروتوكول_ترانسبورت_أساس_ابولو_سوبروتوكول": "gql.transport.websockets_protocol.WebsocketsProtocolTransportBase.APOLLO_SUBPROTOCOL",
    "جي_كيو_إل_ترانسبورت_ويبسوكيتس_بروتوكول_ويبسوكيتس_بروتوكول_ترانسبورت_أساس_جرافقلوس_سوبروتوكول": "gql.transport.websockets_protocol.WebsocketsProtocolTransportBase.GRAPHQLWS_SUBPROTOCOL",
}

IMPORT_MODULES = ['gql', 'gql.cli', 'gql.client', 'gql.dsl', 'gql.gql', 'gql.graphql_request', 'gql.transport.appsync_auth', 'gql.transport.appsync_websockets', 'gql.transport.async_transport', 'gql.transport.common.adapters.connection', 'gql.transport.common.adapters.websockets', 'gql.transport.common.base', 'gql.transport.common.batch', 'gql.transport.common.listener_queue', 'gql.transport.exceptions', 'gql.transport.file_upload', 'gql.transport.local_schema', 'gql.transport.phoenix_channel_websockets', 'gql.transport.requests', 'gql.transport.transport', 'gql.transport.websockets', 'gql.transport.websockets_protocol', 'gql.utilities.build_client_schema', 'gql.utilities.get_introspection_query_ast', 'gql.utilities.node_tree', 'gql.utilities.parse_result', 'gql.utilities.serialize_variable_values', 'gql.utilities.update_schema_enum', 'gql.utilities.update_schema_scalars', 'gql.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GQL_HELP = [
    "# gql - عميل GraphQL",
]

_GQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GQL_CONSTS:
        return GQL_CONSTS[word]
    if word in GQL_FUNCS:
        return GQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GQL_TOKEN.sub(_gql_replace, text)
