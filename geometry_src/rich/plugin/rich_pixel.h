#pragma once

// Original RichPixel electronics model by Marco Mirazita, ported unchanged from GEMC2.
class RichPixel {

private:

  /* charge of the electron in fC */
  const double Qe = 1.602e-4;


  /* ----------------------- */
  /* MAPMT parameters */
  int PmtType = 0;
  double Gain = 3e6;
  double G1 = 1;
  double GN = 1;
  double d1Ratio = 1;
  int nStages = 1;

  /* ----------------------- */
  /* MAROC parameters */

  /* MAROC charge saturation (fC) */
  const double MarocMaxQ = 2500;


  /* ADC conversion factors */

  /* conversion from fC to MAROC binary ADC units */
  const double DAC = 0.82;

  /* Pedestal in DAC units */
  const int Pedestal = 0;



  /* TDC conversion factors */

  /* scaling factor to convert the threshold used for the timing to the one used to cut hits */
  double ThresholdScale = 1;

  /* from charge to time */
  double q0_t = 0;
  double p_t[5] = {0, 0, 0, 0, 0};
  double m_t = 0;
  double q_t =0;

  /* from charge to duration */
  double p0_d = 0;
  double p1_d = 0;

  double alphaD = 0.;

  /* MAROC settings */

  /* Default threshold at +25 DAC */
  double StdTrhesholdDAC = 25;

  /* MAROC shaping gain */
  double MarocG = 1;

  /* Relative Threshold setting (between 1 and 2) */
  double MarocThrF = 1;

  /* TDC threshold in charge */
  double MarocThrCharge = 0;

  /* Time offset (ns) */
  double TimeOffset = -50;

  /* Time sigma resolution for the gaussian smearing */
  double TimeResol_H12700 = 0.35;
  double TimeResol_H8500 = 0.4;

  /* Total Time sigma resolution for the gaussian smearing */
  double TimeResol = 0;
  /* Output Signal quantities */
  int npe;

  double qadc;
  int ADC;

  double qtdc;
  double t1, t2;
  double duration;

  double pmt_time;
  double maroc_time;
  double hit_time;

  void GenerateNpe(int n0);

  void ChargeToTime();
  void ChargeToDuration();


public:

  RichPixel(int type=12700);

  void InitReadout(int pmttype, double pmtgain, double marocgain, double marocthr);
  void InitPmt(int type=12700, double g=3e6);
  void InitMaroc(double g=1, double th=1);


  void Clear();

  int get_PmtType() { return PmtType; }
  int get_Npe() { return npe; }
  double get_ChargeADC() { return qadc; }
  int get_ADC() { return ADC; }

  double get_ChargeTDC() { return qtdc; }
  double get_HitTime() { return hit_time; }
  double get_PmtTime() { return pmt_time; }
  double get_MarocTime() { return maroc_time; }
  int get_DigiT1() { return (int)t1; }
  int get_DigiT2() { return (int)t2; }
  double get_T1() { return t1; }
  double get_T2() { return t2; }
  int get_Duration() { return (int)(t2-t1); }
  bool GenerateADC(int n0, double t0=0);
  bool GenerateTDC(int n0, double t0=0);
  bool GenerateTDCfromADC(double qadc, double t0);

  void PrintPmt();
  void PrintMaroc();
  void PrintEvent();

};
