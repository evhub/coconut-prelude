#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x527798d5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Money/Currencies.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Money.Currencies: the units of the currencies that the safe-money package knows.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.base.num import Rational  #8 (line in Coconut source)

#: currencies, what one of them is called, and what a hundredth of it is, which is
#: the smallest unit
_CENTS = """
AED dirham fils
AFN afghani pul
AMD dram luma
ANG guilder cent
AOA kwanza centimo
ARS peso centavo
AUD dollar cent
AWG florin cent
AZN manat qapik
BAM mark fening
BBD dollar cent
BDT taka paisa
BGN lev stotinka
BIF franc centime
BMD dollar cent
BND dollar sen
BOB boliviano centavo
BRL real centavo
BSD dollar cent
BTN ngultrum chetrum
BWP pula thebe
BYN ruble kapiejka
BYR ruble kapiejka
BZD dollar cent
CAD dollar cent
CDF franc centime
CHF franc rappen
CLP peso centavo
CNY yuan fen
COP peso centavo
CRC colon centimo
CUC peso centavo
CUP peso centavo
CVE escudo centavo
CZK koruna haler
DJF franc centime
DKK krone ore
DOP peso centavo
DZD dinar santeem
EGP pound piastre
ERN nafka cent
ETB birr santim
EUR euro cent
FJD dollar cent
FKP pound penny
GBP pound penny
GEL lari tetri
GHS cedi pesewa
GIP pound penny
GMD dalasi butut
GNF franc centime
GTQ quetzal centavo
GYD dollar cent
HKD dollar cent
HNL lempira centavo
HRK kuna lipa
HTG gourde centime
HUF forint filler
IDR rupiah sen
ILS shekel agora
INR rupee paisa
IRR rial dinar
ISK krona eyrir
JMD dollar cent
JOD dinar piastre
JPY yen sen
KES shilling cent
KGS som tyiyn
KHR riel sen
KMF franc centime
KPW won chon
KRW won jeon
KYD dollar cent
KZT tenge tiyin
LAK kip att
LBP pound piastre
LKR rupee cent
LRD dollar cent
LSL loti sente
MAD dirham centime
MDL leu ban
MKD denar deni
MMK kyat pya
MNT tugrik mongo
MOP pataca avo
MUR rupee cent
MVR rufiyaa laari
MWK kwacha tambala
MXN peso centavo
MYR ringgit sen
MZN metical centavo
NAD dollar cent
NGN naira kobo
NIO cordoba centavo
NOK krone ore
NPR rupee paisa
NZD dollar cent
PAB balboa centesimo
PEN sol centimo
PGK kina toea
PHP peso centavo
PKR rupee paisa
PLN zloty grosz
PYG guarani centimo
QAR riyal dirham
RON leu ban
RSD dinar para
RUB ruble kopek
RWF franc centime
SAR riyal halala
SBD dollar cent
SCR rupee cent
SDG pound piastre
SEK krona ore
SGD dollar cent
SHP pound penny
SLL leone cent
SOS shilling cent
SRD dollar cent
SSP pound piastre
STD dobra centimo
SVC colon centavo
SYP pound piastre
SZL lilangeni cent
THB baht satang
TJS somoni diram
TMT manat tennesi
TOP pa'anga seniti
TRY lira kurus
TTD dollar cent
TWD dollar cent
TZS shilling cent
UAH hryvnia kopiyka
UGX shilling cent
USD dollar cent
USN dollar cent
UYU peso centesimo
UZS som tiyin
VEF bolivar centimo
VES bolivar centimo
WST tala sene
XAF franc centime
XCD dollar cent
XOF franc centime
XPF franc centime
YER rial fils
ZAR rand cent
ZMW kwacha ngwee
ZWL dollar cent
"""  #162 (line in Coconut source)

#: the smallest unit of a currency, and how many of each unit there are in one of it
_OTHERS: T.Dict[str, (_coconut.typing.Tuple[str, T.Dict[str, int]])] = {  #165 (line in Coconut source)
    "ALL": ("lek", {"lek": 1, "qindarke": 100}),  #166 (line in Coconut source)
    "BHD": ("fils", {"dinar": 1, "fils": 1000}),  #167 (line in Coconut source)
    "IQD": ("fils", {"dinar": 1, "fils": 1000}),  #168 (line in Coconut source)
    "KWD": ("fils", {"dinar": 1, "fils": 1000}),  #169 (line in Coconut source)
    "LYD": ("dirham", {"dinar": 1, "dirham": 1000}),  #170 (line in Coconut source)
    "MGA": ("iraimbilanja", {"ariary": 1, "iraimbilanja": 5}),  #171 (line in Coconut source)
    "MRO": ("khoums", {"ouguiya": 1, "khoums": 5}),  #172 (line in Coconut source)
    "OMR": ("baisa", {"rial": 1, "baisa": 1000}),  #173 (line in Coconut source)
    "TND": ("millime", {"dinar": 1, "millime": 1000}),  #174 (line in Coconut source)
    "VND": ("hao", {"dong": 1, "hao": 10}),  #175 (line in Coconut source)
    "VUV": ("vatu", {"vatu": 1}),  #176 (line in Coconut source)
    "BTC": ("satoshi", {"bitcoin": 1, "millibitcoin": 1000, "satoshi": 100000000}),  #177 (line in Coconut source)
    "ETH": (  #178 (line in Coconut source)
        "wei", {  #179 (line in Coconut source)
            "ether": 1,  #181 (line in Coconut source)
            "milliether": 1000,  #182 (line in Coconut source)
            "microether": 1000000,  #183 (line in Coconut source)
            "wei": 1000000000000000000}),  #184 (line in Coconut source)
    "ADA": ("lovelace", {"ada": 1, "lovelace": 1000000}),  #187 (line in Coconut source)
    "LTC": ("photon", {"litecoin": 1, "lite": 1000, "photon": 100000000}),  #188 (line in Coconut source)
    "XRP": ("drop", {"ripple": 1, "drop": 1000000}),  #189 (line in Coconut source)
    "XMR": (  #190 (line in Coconut source)
        "piconero", {  #191 (line in Coconut source)
            "monero": 1,  #193 (line in Coconut source)
            "decinero": 10,  #194 (line in Coconut source)
            "centinero": 100,  #195 (line in Coconut source)
            "millinero": 1000,  #196 (line in Coconut source)
            "micronero": 1000000,  #197 (line in Coconut source)
            "nanonero": 1000000000,  #198 (line in Coconut source)
            "piconero": 1000000000000})}  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

#: currencies whose units have no names, and how many of the smallest there are
_UNNAMED: T.Dict[str, int] = {  #205 (line in Coconut source)
    "BOV": 100,  #206 (line in Coconut source)
    "CHE": 100,  #207 (line in Coconut source)
    "CHW": 100,  #208 (line in Coconut source)
    "CLF": 10000,  #209 (line in Coconut source)
    "COU": 100,  #210 (line in Coconut source)
    "MXV": 100,  #211 (line in Coconut source)
    "UYI": 1,  #212 (line in Coconut source)
    "UYW": 10000,  #213 (line in Coconut source)
    "XDR": 1,  #214 (line in Coconut source)
    "XSU": 1,  #215 (line in Coconut source)
    "XUA": 1}  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)

#: how much of some unit a troy ounce of a metal is
_OUNCE: T.Dict[str, Rational] = {  #220 (line in Coconut source)
    "troy-ounce": _Fraction(1, 1),  #221 (line in Coconut source)
    "grain": _Fraction(480, 1),  #222 (line in Coconut source)
    "milligrain": _Fraction(480000, 1),  #223 (line in Coconut source)
    "micrograin": _Fraction(480000000, 1),  #224 (line in Coconut source)
    "kilogram": _Fraction(31103477, 1000000000),  #225 (line in Coconut source)
    "gram": _Fraction(31103477, 1000000),  #226 (line in Coconut source)
    "milligram": _Fraction(31103477, 1000),  #227 (line in Coconut source)
    "microgram": _Fraction(31103477, 1)}  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


def _all_scales() -> T.Dict[str, T.Dict[_coconut.typing.Optional[str], Rational]]:  #232 (line in Coconut source)
    """For each currency, how many of each unit it has, with the smallest as None."""  #233 (line in Coconut source)
    cents = [row.split() for row in _CENTS.strip().splitlines()]  #234 (line in Coconut source)
    return T.cast(T.Any, {  #235 (line in Coconut source)
        name: {whole: _Fraction(1), cent: _Fraction(100), None: _Fraction(100)}  #236 (line in Coconut source)
        for name, whole, cent in cents  #237 (line in Coconut source)
        } | {  #238 (line in Coconut source)
        name: {  #239 (line in Coconut source)
            unit: _Fraction(n) for unit, n in [*units.items(), (None, units[smallest])]}  #240 (line in Coconut source)
        for name, (smallest, units) in _OTHERS.items()  #242 (line in Coconut source)
        } | {  #243 (line in Coconut source)
        name: {None: _Fraction(n)} for name, n in _UNNAMED.items()  #244 (line in Coconut source)
        } | {name: dict(_OUNCE) for name in ("XAU", "XAG", "XPD", "XPT")})  #245 (line in Coconut source)


#: what defineCurrency adds to
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_scales)  #232 (line in Coconut source)


scales: T.Dict[str, T.Dict[_coconut.typing.Optional[str], Rational]] = _all_scales()  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)
scales["XBT"] = scales["BTC"]  # NOQA (another name for it)  #250 (line in Coconut source)

__all__ = ["scales",]  #252 (line in Coconut source)
