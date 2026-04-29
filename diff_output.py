diff_dict = {
    'Android.bp': [
    ],
    'src/evcp_main.rs': [
        '''
+    let nvm_helper_service_bundle_clone = nvm_helper_service_bundle.clone();
+    let nvm_context = context;
+    tokio::spawn(async move {
+        loop {
+            let mut nvm_bundle = match NvmHelperServiceBundle::new(Arc::new(SdvComms {
+                context: nvm_context,
+            }))
+            .await
+            {
+                Ok(bundle) => bundle,
+                Err(e) => {
+                    error!(
+                        "Failed to create NvmHelperServiceBundle: {:?}. Retrying in 5s.",
+                        e
+                    );
+                    tokio::time::sleep(tokio::time::Duration::from_secs(5)).await;
+                    continue;
+                }
+            };
+
+            debug!("nvm_helper_service_bundle for ECPU service initializing");
+
+            match nvm_bundle.start().await {
+                Ok(value) => {
+                    debug!("NvmHelperServiceBundle started successfully! {:? }", value);
+                    *nvm_helper_service_bundle_clone.lock().await = Some(nvm_bundle);
+                    info!("nvm_helper_service_bundle for ECPU service started");
+                    break; // Exit the loop on success
+                }
+                Err(err) => {
+                    error!(
+                        "{} Failed to start NvmHelperServiceBundle! {:?}. Retrying in 5s.",
+                        SVC_NAME, err
+                    );
+                }
+            }
+            tokio::time::sleep(tokio::time::Duration::from_secs(5)).await;
        ''' ,
    ],
    'src/evcp_test.rs': [
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test1",
+                )
+                .unwrap(),
+            ),
+        };
+
+        binder::ProcessState::start_thread_pool();
+
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+
+        let (mut evcp_manager, _rx) =
+            EvcpManager::new(nvm_bundle).expect("Failed to create EvcpManager");
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test2",
+                )
+                .unwrap(),
+            ),
+        };
+
+        binder::ProcessState::start_thread_pool();
+
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let (mut evcp_manager, _rx) =
+            EvcpManager::new(nvm_bundle).expect("Failed to create EvcpManager");
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test3",
+                )
+                .unwrap(),
+            ),
+        };
+
+        binder::ProcessState::start_thread_pool();
+
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+
+        let (mut evcp_manager, _rx) =
+            EvcpManager::new(nvm_bundle).expect("Failed to create EvcpManager");
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test4",
+                )
+                .unwrap(),
+            ),
+        };
+
+        binder::ProcessState::start_thread_pool();
+
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test5",
+                )
+                .unwrap(),
+            ),
+        };
+
+        binder::ProcessState::start_thread_pool();
+
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test6",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let mut manager = EvcpManager {
        ''' ,
        '''
+        let (evcp_tx, _) = tokio::sync::mpsc::channel::<EvcpMpsc>(10);
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test7",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let mut manager = EvcpManager {
+            evcp_tx,
+            evcp_state: Arc::new(Mutex::new(EvcpState::new())),
+            dt_tasks: Arc::new(Mutex::new(tokio::task::JoinSet::new())),
+            ev_charge_publisher_opt_arc: Arc::new(Mutex::new(None)),
+            nvm_helper_service_bundle: nvm_bundle,
+        };
+        manager
+            .update_v2xfailure_state(HvV2xFailureT::HV_V2X_FAILURE_T_V2X_SYSTEM_FAILURE)
+            .await;
        ''' ,
        '''
+        let (evcp_tx, _) = tokio::sync::mpsc::channel::<EvcpMpsc>(10);
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test8",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let mut manager = EvcpManager {
+            evcp_tx,
+            evcp_state: Arc::new(Mutex::new(EvcpState::new())),
+            dt_tasks: Arc::new(Mutex::new(tokio::task::JoinSet::new())),
+            ev_charge_publisher_opt_arc: Arc::new(Mutex::new(None)),
+            nvm_helper_service_bundle: nvm_bundle,
+        };
        ''' ,
        '''
+        let (evcp_tx, _) = tokio::sync::mpsc::channel::<EvcpMpsc>(10);
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test9",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let mut manager = EvcpManager {
+            evcp_tx,
+            evcp_state: Arc::new(Mutex::new(EvcpState::new())),
+            dt_tasks: Arc::new(Mutex::new(tokio::task::JoinSet::new())),
+            ev_charge_publisher_opt_arc: Arc::new(Mutex::new(None)),
+            nvm_helper_service_bundle: nvm_bundle,
+        };
        ''' ,
        '''
+        let (evcp_tx, _) = tokio::sync::mpsc::channel::<EvcpMpsc>(10);
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test10",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+        let mut manager = EvcpManager {
+            evcp_tx,
+            evcp_state: Arc::new(Mutex::new(EvcpState::new())),
+            dt_tasks: Arc::new(Mutex::new(tokio::task::JoinSet::new())),
+            ev_charge_publisher_opt_arc: Arc::new(Mutex::new(None)),
+            nvm_helper_service_bundle: nvm_bundle,
+        };
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test20",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+
+        let (manager, _) = EvcpManager::new(nvm_bundle).unwrap();
        ''' ,
        '''
+        // Properly initialize the NVM bundle for this test
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test14",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test17",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test18",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
        ''' ,
        '''
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test19",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
        ''' ,
        '''
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+        let nvm_bundle = Arc::new(Mutex::new(Some(bundle)));
+
+        let (evcp_manager, evcp_rx) = EvcpManager::new(nvm_bundle).unwrap();
        ''' ,
        '''
+
+    #[tokio::test]
+    async fn test_store_and_read_evcp_state_from_db() {
+        // 1. Setup the NVM bundle
+        let test_context = SdvComms {
+            context: ContextRef::create(
+                ServiceFqin::from_str(
+                    "local-vm:com.sdv.ampere.pcu_main.connectivity.EVChargePublisher/test16",
+                )
+                .unwrap(),
+            ),
+        };
+        binder::ProcessState::start_thread_pool();
+        let bundle_result = NvmHelperServiceBundle::new(Arc::new(test_context.clone())).await;
+        assert!(
+            bundle_result.is_ok(),
+            "NvmHelperServiceBundle should initialize with context"
+        );
+        let mut bundle = bundle_result.unwrap();
+        assert!(
+            bundle.start().await.is_ok(),
+            "NvmHelperServiceBundle should start successfully"
+        );
+
+        // 2. Define the state to store
+        let charge_state_to_store = HvChgStateT::HV_CHG_STATE_T_CHARGE_IN_PROGRESS;
+        let v2g_state_to_store =
+            HvV2gServiceStateT::HV_V2G_SERVICE_STATE_T_ACTIVATED_AND_WAITING_FOR_RESUME;
+        let v2x_warning_to_store =
+            HvV2xEnergyDurabilityWarningT::HV_V2X_ENERGY_DURABILITY_WARNING_T_INHIBITION_LEVEL1;
+
+        // 3. Store the state
+        store_evcp_state_to_db(
+            &mut bundle,
+            charge_state_to_store,
+            v2g_state_to_store,
+            v2x_warning_to_store,
+        )
+        .await;
+
+        // 4. Read the state back
+        let read_result = read_evcp_state_from_db(&mut bundle).await;
+        assert!(read_result.is_ok(), "Should successfully read the state");
+        let read_data = read_result.unwrap();
+
+        // 5. Verify the read state
+        assert_eq!(
+            read_data.ev_charge_status.enum_value_or_default(),
+            charge_state_to_store
+        );
+        assert_eq!(
+            read_data.v2g_service_state.enum_value_or_default(),
+            v2g_state_to_store
+        );
+        assert_eq!(
+            read_data
+                .v2x_energy_durability_warning
+                .enum_value_or_default(),
+            v2x_warning_to_store
+        );
+    }
        ''' ,
    ],
    'src/service/evcp_manager.rs': [
        '''
+        let previous_state = self
+            .evcp_state
+            .lock()
+            .await
+            .get_previous_state(EvcpStateType::ChargeState)
+            .cloned();
+        let current_state = self
+            .evcp_state
+            .lock()
+            .await
+            .get_current_state(EvcpStateType::ChargeState)
+            .cloned();
        ''' ,
        '''
+        let previous_state = self
+            .evcp_state
+            .lock()
+            .await
+            .get_previous_state(EvcpStateType::ChargingAlert)
+            .cloned();
+        let current_state = self
+            .evcp_state
+            .lock()
+            .await
+            .get_current_state(EvcpStateType::ChargingAlert)
+            .cloned();
        ''' ,
        '''
+        loop {
+            let (tx, rx) = oneshot::channel();
+            debug!("restore_data method called ");
+            let value_msg = EvcpMpscValue {
+                value_for_msg: true,
+            };
+            let msg = EvcpMpsc {
+                msg_type: EvcpMpscMsgType::READ_DATA,
+                msg_value: value_msg,
+                responder: Some(tx),
+            };
+
+            if let Err(e) = self.evcp_tx.send(msg).await {
+                error!(
+                    "Failed to send RESTORE_DATA message: {:?}. Retrying in 5s.",
+                    e
+                );
+                //tokio::time::sleep(tokio::time::Duration::from_secs(5)).await;
+                //continue;
+            }
+
+            match rx.await {
+                Ok(true) => {
+                    info!("Successfully restored data from NVM.");
+                    break; // Success, exit loop
+                }
+                Ok(false) => {
+                    error!(
+                        "Failed to restore data from NVM, NVM service might be unavailable. Retrying in 5s."
+                    );
+                }
+                Err(e) => {
+                    error!(
+                        "Failed to receive response for RESTORE_DATA: {:?}. Retrying in 5s.",
+                        e
+                    );
+                }
+            }
+            tokio::time::sleep(tokio::time::Duration::from_secs(5)).await;
        ''' ,
        '''
+    ) -> bool {
+        debug!("read_evcp_state_from_nvm() ");
+
+        match read_evcp_state_from_db(nvm_helper_service_bundle).await {
+            Ok(evcp_state_s) => {
+                info!("ECPU state read from NVM: {:?}", evcp_state_s);
+
+                self.evcp_state.lock().await.update_state(
+                    EvcpStateType::ChargeState,
+                    EvcpStateValue::ChargeState(
+                        evcp_state_s.ev_charge_status.enum_value_or_default(),
+                    ),
+                );
+                self.evcp_state.lock().await.update_state(
+                    EvcpStateType::V2GServiceState,
+                    EvcpStateValue::V2GServiceState(
+                        evcp_state_s.v2g_service_state.enum_value_or_default(),
+                    ),
+                );
        ''' ,
        '''
+                self.evcp_state.lock().await.update_state(
+                    EvcpStateType::V2xEnergyDurabilityWarning,
+                    EvcpStateValue::V2xEnergyDurabilityWarning(
+                        evcp_state_s
+                            .v2x_energy_durability_warning
+                            .enum_value_or_default(),
+                    ),
+                );
+                true
+            }
        ''' ,
        '''
+                // If the database file is not found, it's not an error; it's a fresh start.
+                // We treat this as a success and proceed with the default state.
+                // Any other error is a genuine failure.
+                if e.status_code() == SdvStatusCode::NotFound {
+                    info!(
+                        "NVM database not found. Starting with default state. This is normal on a fresh start."
+                    );
+                    true // Treat "Not Found" as a success for startup purposes.
+                } else {
+                    error!("Failed to read state from NVM: {:?}", e);
+                    false // Other I/O errors are actual failures.
+                }
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_charge_state: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_CHARGESTATE_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_v2gservice_state: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_V2GSERVICESTATE_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_v2xfailurealert_event: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_V2XFAILURE_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_v2xenergydurabilitywarning_event: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_V2XENERGYDURABILITYWARNING_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_chargingalert_event: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_CHARGINGALERT_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
        '''
+    tokio::spawn(async move {
+        let mut nvm_bundle_guard = nvm_helper_service_bundle.lock().await;
+        if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+            match read_evcp_state_from_db(nvm_bundle).await {
+                Ok(evcp_state_s) => {
+                    info!("Successfully read state from NVM: {:?}", evcp_state_s);
+                }
+                Err(e) => {
+                    if e.status_code() == SdvStatusCode::NotFound {
+                        info!(
+                            "NVM database not found. Starting with default state. This is normal on a fresh start."
+                        );
+                    } else {
+                        warn!(
+                            "Failed to read state from NVM, skipping message processing: {:?}",
+                            e
+                        );
+                        return; // Return from the spawned task
+                    }
+                }
+            }
+        } else {
+            warn!("NVM service not available, skipping message processing for charge state");
+            return;
+        }
        ''' ,
        '''
+        let value = EvcpMpscValue {
+            value_chargeusocreachablewarning_event: data.value.enum_value_or_default(),
+        };
+        let msg = EvcpMpsc {
+            msg_type: EvcpMpscMsgType::SUBSCRIBE_CHARGEUSOCREACHABLEWARNING_DATA,
+            msg_value: value,
+            responder: None,
+        };
+        let _ = tx_topic_auth.try_send(msg);
+    });
        ''' ,
    ],
    'src/service/evcp_thread.rs': [
        '''
+                    let mut success = false;
+                    let mut nvm_bundle_guard =
+                        evcp_manager_instance.nvm_helper_service_bundle.lock().await;
+                    if let Some(nvm_bundle) = &mut *nvm_bundle_guard {
+                        success = evcp_manager_instance
+                            .read_evcp_state_from_nvm(nvm_bundle)
+                            .await;
+                    } else {
+                        error!("NVM service not available for READ_DATA");
+                    }
+                    if let Some(responder) = message.responder {
+                        let _ = responder.send(success);
+                    }
        ''' ,
    ],
    'src/states/evcp_state.rs': [
    ],
    'src/storage/evcp_storage.rs': [
    ],
}
