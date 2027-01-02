#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cc4a877

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_jose.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Crypto.JOSE and Crypto.JWT, with the RFCs' own examples."""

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



import base64  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #13 (line in Coconut source)
from prelude.Crypto.JOSE.Types import base64url  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JWT")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Crypto.JWT import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
import prelude.Data.Aeson as A  #16 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #17 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #18 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDay  #19 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #19 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #19 (line in Coconut source)


_KEYS = (  #29 (line in Coconut source)
    '{"keys":[{"kty":"EC","crv":"P-256","x":"MKBCTNIcKUSDii11ySs3526iDZ8AiTo7Tu6KPAqv7D4"'  #30 (line in Coconut source)
    + ',"y":"4Etl6SRW2YiLUrN5vfvVHuhp7x8PxltmWWlbbM4IFyM","d":"870MB6gfuTJ4HtUnUvYMyJpr5eUZ'  #31 (line in Coconut source)
    + 'NP4Bk43bVdj3eAE","use":"enc","kid":"1"},{"kty":"RSA","n":"0vx7agoebGcQSuuPiLJXZptN9n'  #32 (line in Coconut source)
    + 'ndrQmbXEps2aiAFbWhM78LhWx4cbbfAAtVT86zwu1RK7aPFFxuhDR1L6tSoc_BJECPebWKRXjBZCiFV4n3ok'  #33 (line in Coconut source)
    + 'njhMstn64tZ_2W-5JsGY4Hc5n9yBXArwl93lqt7_RN5w6Cf0h4QyQ5v-65YGjQR0_FDW2QvzqY368QQMicAt'  #34 (line in Coconut source)
    + 'aSqzs8KJZgnYb9c7d0zgdAZHzu6qMQvRL5hajrn1n91CbOpbISD08qNLyrdkt-bFTWhAI4vMQFh6WeZu0fM4'  #35 (line in Coconut source)
    + 'lFd2NcRwr3XPksINHaQ-G_xBniIqbw0Ls1jF44-csFCur-kEgU8awapJzKnqDKgw","e":"AQAB","d":"X4'  #36 (line in Coconut source)
    + 'cTteJY_gn4FYPsXB8rdXix5vwsg1FLN5E3EaG6RJoVH-HLLKD9M7dx5oo7GURknchnrRweUkC7hT5fJLM0Wb'  #37 (line in Coconut source)
    + 'FAKNLWY2vv7B6NqXSzUvxT0_YSfqijwp3RTzlBaCxWp4doFk5N2o8Gy_nHNKroADIkJ46pRUohsXywbReAdY'  #38 (line in Coconut source)
    + 'aMwFs9tv8d_cPVY3i07a3t8MN6TNwm0dSawm9v47UiCl3Sk5ZiG7xojPLu4sbg1U2jx4IBTNBznbJSzFHK66'  #39 (line in Coconut source)
    + 'jT8bgkuqsk0GjskDJk19Z4qwjwbsnn4j2WBii3RL-Us2lGVkY8fkFzme1z0HbIkfz0Y6mqnOYtqc0X4jfcKo'  #40 (line in Coconut source)
    + 'AC8Q","p":"83i-7IvMGXoMXCskv73TKr8637FiO7Z27zv8oj6pbWUQyLPQBQxtPVnwD20R-60eTDmD2ujnM'  #41 (line in Coconut source)
    + 't5PoqMrm8RfmNhVWDtjjMmCMjOpSXicFHj7XOuVIYQyqVWlWEh6dN36GVZYk93N8Bc9vY41xy8B9RzzOGVQz'  #42 (line in Coconut source)
    + 'XvNEvn7O0nVbfs","q":"3dfOR9cuYq-0S-mkFLzgItgMEfFzB2q3hWehMuG0oCuqnb3vobLyumqjVZQO1dI'  #43 (line in Coconut source)
    + 'rdwgTnCdpYzBcOfW5r370AFXjiWft_NGEiovonizhKpo9VVS78TzFgxkIdrecRezsZ-1kYd_s1qDbxtkDEgf'  #44 (line in Coconut source)
    + 'AITAG9LUnADun4vIcb6yelxk","dp":"G4sPXkc6Ya9y8oJW9_ILj4xuppu0lzi_H7VTkS8xj5SdX3coE0oi'  #45 (line in Coconut source)
    + 'mYwxIi2emTAue0UOa5dpgFGyBJ4c8tQ2VF402XRugKDTP8akYhFo5tAA77Qe_NmtuYZc3C3m3I24G2GvR5sS'  #46 (line in Coconut source)
    + 'DxUyAN2zq8Lfn9EUms6rY3Ob8YeiKkTiBj0","dq":"s9lAH9fggBsoFR8Oac2R_E2gw282rT2kGOAhvIllE'  #47 (line in Coconut source)
    + 'TE1efrA6huUUvMfBcMpn8lqeW6vzznYY5SSQF7pMdC_agI3nG8Ibp1BUb0JUiraRNqUfLhcQb_d9GF4Dh7e7'  #48 (line in Coconut source)
    + '4WbRsobRonujTYN1xCaP6TO61jvWrX-L18txXw494Q_cgk","qi":"GyM_p6JrXySiz1toFgKbWV-JdI3jQ4'  #49 (line in Coconut source)
    + 'ypu9rbMWx3rQJBfmt0FoYzgUIZEVFEcOqwemRN81zoDAaa-Bk0KWNGDjJHZDdDmFhW3AN7lI-puxk_mHZGJ1'  #50 (line in Coconut source)
    + '1rxyR8O55XLSe3SPmRfKwZI6yU24ZxvQKFYItdldUKGzO6Ia6zTKhAVRU","alg":"RS256","kid":"2011'  #51 (line in Coconut source)
    + '-04-29"}]}')  #52 (line in Coconut source)

_CERTIFICATE = (  #55 (line in Coconut source)
    'MIIDQjCCAiqgAwIBAgIGATz/FuLiMA0GCSqGSIb3DQEBBQUAMGIxCzAJBgNVBAYTAlVTMQswCQYDVQQIEwJD'  #56 (line in Coconut source)
    + 'TzEPMA0GA1UEBxMGRGVudmVyMRwwGgYDVQQKExNQaW5nIElkZW50aXR5IENvcnAuMRcwFQYDVQQDEw5Ccmlh'  #57 (line in Coconut source)
    + 'biBDYW1wYmVsbDAeFw0xMzAyMjEyMzI5MTVaFw0xODA4MTQyMjI5MTVaMGIxCzAJBgNVBAYTAlVTMQswCQYD'  #58 (line in Coconut source)
    + 'VQQIEwJDTzEPMA0GA1UEBxMGRGVudmVyMRwwGgYDVQQKExNQaW5nIElkZW50aXR5IENvcnAuMRcwFQYDVQQD'  #59 (line in Coconut source)
    + 'Ew5CcmlhbiBDYW1wYmVsbDCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAL64zn8/QnHYMeZ0Lnco'  #60 (line in Coconut source)
    + 'XaEde1fiLm1jHjmQsF/449IYALM9if6amFtPDy2yvz3YlRij66s5gyLCyO7ANuVRJx1NbgizcAblIgjtdf/u'  #61 (line in Coconut source)
    + '3WG7K+IiZhtELto/A7Fck9Ws6SQvzRvOE8uSirYbgmj6He4iO8NCyvaK0jIQRMMGQwsU1quGmFgHIXPLfnpn'  #62 (line in Coconut source)
    + 'fajr1rVTAwtgV5LEZ4Iel+W1GC8ugMhyr4/p1MtcIM42EA8BzE6ZQqC7VPqPvEjZ2dbZkaBhPbiZAS3YeYBR'  #63 (line in Coconut source)
    + 'DWm1p1OZtWamT3cEvqqPpnjL1XyW+oyVVkaZdklLQp2Btgt9qr21m42f4wTw+Xrp6rCKNb0CAwEAATANBgkq'  #64 (line in Coconut source)
    + 'hkiG9w0BAQUFAAOCAQEAh8zGlfSlcI0o3rYDPBB07aXNswb4ECNIKG0CETTUxmXl9KUL+9gGlqCz5iWLOgWs'  #65 (line in Coconut source)
    + 'nrcKcY0vXPG9J1r9AqBNTqNgHq2G03X09266X5CpOe1zFo+Owb1zxtp3PehFdfQJ610CDLEaS9V9Rqp17hCy'  #66 (line in Coconut source)
    + 'ybEpOGVwe8fnk+fbEL2Bo3UPGrpsHzUoaGpDftmWssZkhpBJKVMJyf/RuP2SmmaIzmnw9JiSlYhzo4tpzd5r'  #67 (line in Coconut source)
    + 'FXhjRbg4zW9C+2qok+2+qDM1iJ684gPHMIY8aLWrdgQTxkumGmTqgawR+N5MDtdPTEQ0XfIBc2cJEUyMTY5M'  #68 (line in Coconut source)
    + 'PvACWpkA6SdS4xSvdXK3IVfOWA==')  #69 (line in Coconut source)

_CERTIFIED = (  #72 (line in Coconut source)
    '{"kty":"RSA","use":"sig","kid":"1b94c","n":"vrjOfz9Ccdgx5nQudyhdoR17V-IubWMeOZCwX_jj'  #73 (line in Coconut source)
    + '0hgAsz2J_pqYW08PLbK_PdiVGKPrqzmDIsLI7sA25VEnHU1uCLNwBuUiCO11_-7dYbsr4iJmG0Qu2j8DsVyT'  #74 (line in Coconut source)
    + '1azpJC_NG84Ty5KKthuCaPod7iI7w0LK9orSMhBEwwZDCxTWq4aYWAchc8t-emd9qOvWtVMDC2BXksRngh6X'  #75 (line in Coconut source)
    + '5bUYLy6AyHKvj-nUy1wgzjYQDwHMTplCoLtU-o-8SNnZ1tmRoGE9uJkBLdh5gFENabWnU5m1ZqZPdwS-qo-m'  #76 (line in Coconut source)
    + 'eMvVfJb6jJVWRpl2SUtCnYG2C32qvbWbjZ_jBPD5eunqsIo1vQ","e":"AQAB"}')  #77 (line in Coconut source)

_RSA = (  #80 (line in Coconut source)
    '{"kty":"RSA","n":"ofgWCuLjybRlzo0tZWJjNiuSfb4p4fAkd_wWJcyQoTbji9k0l8W26mPddxHmfHQp-V'  #81 (line in Coconut source)
    + 'aw-4qPCJrcS2mJPMEzP1Pt0Bm4d4QlL-yRT-SFd2lZS-pCgNMsD1W_YpRPEwOWvG6b32690r2jZ47soMZo9w'  #82 (line in Coconut source)
    + 'Gzjb_7OMg0LOL-bSf63kpaSHSXndS5z5rexMdbBYUsLA9e-KXBdQOS-UTo7WTBEMa2R2CapHg665xsmtdVMT'  #83 (line in Coconut source)
    + 'BQY4uDZlxvb3qCo5ZwKh9kG4LT6_I5IhlJH7aGhyxXFvUK-DWNmoudF8NAco9_h9iaGNj8q2ethFkMLs91kz'  #84 (line in Coconut source)
    + 'k2PAcDTW9gb54h4FRWyuXpoQ","e":"AQAB","d":"Eq5xpGnNCivDflJsRQBXHx1hdR1k6Ulwe2JZD50LpX'  #85 (line in Coconut source)
    + 'yWPEAeP88vLNO97IjlA7_GQ5sLKMgvfTeXZx9SE-7YwVol2NXOoAJe46sui395IW_GO-pWJ1O0BkTGoVEn2b'  #86 (line in Coconut source)
    + 'KVRUCgu-GjBVaYLU6f3l9kJfFNS3E0QbVdxzubSu3Mkqzjkn439X0M_V51gfpRLI9JYanrC4D4qAdGcopV_0'  #87 (line in Coconut source)
    + 'ZHHzQlBjudU2QvXt4ehNYTCBr6XCLQUShb1juUO1ZdiYoFaFQT5Tw8bGUl_x_jTj3ccPDVZFD9pIuhLhBOne'  #88 (line in Coconut source)
    + 'ufuBiB4cS98l2SR_RQyGWSeWjnczT0QU91p1DhOVRuOopznQ"}')  #89 (line in Coconut source)

_SMALL_RSA = (  #92 (line in Coconut source)
    '{"qi":"qYMpiKTOyFktv0Z3pQbig1RNA1xH35HMtjwISviC_bGo2zvzrYztBC_RzWsw3Nwsc32n65HIdpNba'  #93 (line in Coconut source)
    + 'u1UhB3EwQ","p":"3ovj_M4MMJamOtjhtjswZhhwSYBiK6f2TjIEWiji-XV9SRcoyJsnp5flpeXVTEXS_PgL'  #94 (line in Coconut source)
    + 'mjtUi2MLGAvXLlTtyQ","n":"yy1luWS19u8F-9eAdJ2iwCvuFrjOKuj1YBeNegPZpMJ9mhi8YISQLg-FTFR'  #95 (line in Coconut source)
    + 'J68FzMeZM0liJq9mm-tNfPsNFxU7VM_sha2jWuJI32u3W5m7myTb8vNjHAd8acvuIRJ3hoJpJtSc1XBHHHIU'  #96 (line in Coconut source)
    + 'K6lXNepHwQMjSCWtTY2wjRMKvYBU","q":"6bgjSNOcMzZMh64q66kIU68_U6wHwdbSFyLLtwVORsEYPhQUj'  #97 (line in Coconut source)
    + 'WEoO7thY9j7m5NLRWgumoPIdDlLhOOnEf_V7Q","d":"Mordhkv-VCpLs8V9KAVayjFjbfWVG-mNuNTDFfpF'  #98 (line in Coconut source)
    + 'Nw5GzoGewufXMg4cW8uQA_zAmkYvEBiETuK6_iR8yhErlqMwFA4mdS4Yq0OqOPd9rCalUOoJf8cV1W5scsWX'  #99 (line in Coconut source)
    + 'mL-xX_TmnGnIpjYcDJw6Zw0KP7hvHKPTPUriY2Zb--LLhaE","dp":"EgxgUglX3bzqAE3EiGXmd_E1chCSZ'  #100 (line in Coconut source)
    + 'Z36kL7nsXQtbDPGFF5ndVV38tST0E-Ca-whv1hSgJCdO6ytoqabLeu_WQ","e":"AQAB","dq":"3gLqkY1h'  #101 (line in Coconut source)
    + 'vUwBGomZf85LeKLp9uNdYwZa_1swRCSoHJHkI2QTudDm1QbEFoLRTxF12PKEAobYbX7Xe958n550aQ","kty'  #102 (line in Coconut source)
    + '":"RSA"}')  #103 (line in Coconut source)

_EC = (  #106 (line in Coconut source)
    '{"kty":"EC","crv":"P-256","x":"f83OJ3D2xF1Bg8vub9tLe1gHMzV76e8Tus9uPHvRVEU","y":"x_F'  #107 (line in Coconut source)
    + 'EzRu9m36HLN_tue659LNpXW6pCyStikYjKIWI5a0","d":"jpsQnnGQmL-YBIffH1136cspYG6-0iY7X1fCE'  #108 (line in Coconut source)
    + '9-E9LI"}')  #109 (line in Coconut source)

_TWO = (  #112 (line in Coconut source)
    '{"payload":"eyJpc3MiOiJqb2UiLA0KICJleHAiOjEzMDA4MTkzODAsDQogImh0dHA6Ly9leGFtcGxlLmNv'  #113 (line in Coconut source)
    + 'bS9pc19yb290Ijp0cnVlfQ","signatures":[{"protected":"eyJhbGciOiJSUzI1NiJ9","header":{'  #114 (line in Coconut source)
    + '"kid":"2010-12-29"},"signature":"cC4hiUPoj9Eetdgtv3hF80EGrhuB__dzERat0XF9g2VtQgr9PJb'  #115 (line in Coconut source)
    + 'u3XOiZj5RZmh7AAuHIm4Bh-0Qc_lF5YKt_O8W2Fp5jujGbds9uJdbF9CUAr7t1dnZcAcQjbKBYNX4BAynRFd'  #116 (line in Coconut source)
    + 'iuB--f_nZLgrnbyTyWzO75vRK5h6xBArLIARNPvkSjtQBMHlb1L07Qe7K0GarZRmB_eSN9383LcOLn6_dO--'  #117 (line in Coconut source)
    + 'xi12jzDwusC-eOkHWEsqtFZESc6BfI7noOPqvhJ1phCnvWh6IeYI2w9QOYEUipUTI8np6LbgGY9Fs98rqVt5'  #118 (line in Coconut source)
    + 'AXLIhWkWywlVmtVrBp0igcN_IoypGlUPQGe77Rw"},{"protected":"eyJhbGciOiJFUzI1NiJ9","heade'  #119 (line in Coconut source)
    + 'r":{"kid":"e9bc097a-ce51-4036-9562-d2ade882db0d"},"signature":"DtEhU3ljbEg8L38VWAfUA'  #120 (line in Coconut source)
    + 'qOyKAM6-Xx-F4GawxaepmXFCgfTjDxw5djxLa8ISlSApmWQxfKTUJqPP3-Kg6NU1Q"}]}')  #121 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _utc(y: int, m: int, d: int, h: int=0, mi: int=0, s: int=0) -> UTCTime:  #125 (line in Coconut source)
    return _coconut_tail_call_of(UTCTime)(fromGregorian(y, m, d), secondsToDiffTime(h * 3600 + mi * 60 + s))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc)  #125 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def _run(m: JOSE[_coconut_typevar_X_0]) -> Either[T.Any, _coconut_typevar_X_0]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runJOSE(m))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #129 (line in Coconut source)


def _key(text: str) -> JWK:  #132 (line in Coconut source)
    return T.cast(T.Any, A.eitherDecode(JWK, text)).x  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #132 (line in Coconut source)


_OCT = (  #135 (line in Coconut source)
    '{"kty":"oct","k":"AyM1SysPpbyDfgZld3umj1qzKObwVMkoqQ-EstJQLr_T-1qS0gZH75aKtMN3Yj0iPS4h'  #136 (line in Coconut source)
    + 'cgUuTwjAzZr1Z9CAow"}')  #137 (line in Coconut source)

_ED = (  #140 (line in Coconut source)
    '{"kty":"OKP","crv":"Ed25519","d":"nWGxne_9WmC6hEr0kuwsxERJxWl7MmkZcDusAxyuf2A",'  #141 (line in Coconut source)
    + '"x":"11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"}')  #142 (line in Coconut source)

_BODY = (  #145 (line in Coconut source)
    "eyJpc3MiOiJqb2UiLA0KICJleHAiOjEzMDA4MTkzODAsDQogImh0dHA6Ly9leGFt"  #146 (line in Coconut source)
    + "cGxlLmNvbS9pc19yb290Ijp0cnVlfQ")  #147 (line in Coconut source)

#: the tokens in RFC 7515's appendices
_HS256 = f"eyJ0eXAiOiJKV1QiLA0KICJhbGciOiJIUzI1NiJ9.{_BODY}.dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"  #151 (line in Coconut source)
_ES256 = (  #152 (line in Coconut source)
    f"eyJhbGciOiJFUzI1NiJ9.{_BODY}."  #153 (line in Coconut source)
    + "DtEhU3ljbEg8L38VWAfUAqOyKAM6-Xx-F4GawxaepmXFCgfTjDxw5djxLa8ISlSApmWQxfKTUJqPP3-Kg6NU1Q")  #154 (line in Coconut source)
_RS256 = (  #156 (line in Coconut source)
    f"eyJhbGciOiJSUzI1NiJ9.{_BODY}."  #157 (line in Coconut source)
    + "cC4hiUPoj9Eetdgtv3hF80EGrhuB__dzERat0XF9g2VtQgr9PJbu3XOiZj5RZmh7AAuHIm4Bh-0Qc_lF5YKt"  #158 (line in Coconut source)
    + "_O8W2Fp5jujGbds9uJdbF9CUAr7t1dnZcAcQjbKBYNX4BAynRFdiuB--f_nZLgrnbyTyWzO75vRK5h6xBArL"  #159 (line in Coconut source)
    + "IARNPvkSjtQBMHlb1L07Qe7K0GarZRmB_eSN9383LcOLn6_dO--xi12jzDwusC-eOkHWEsqtFZESc6BfI7no"  #160 (line in Coconut source)
    + "OPqvhJ1phCnvWh6IeYI2w9QOYEUipUTI8np6LbgGY9Fs98rqVt5AXLIhWkWywlVmtVrBp0igcN_IoypGlUPQ"  #161 (line in Coconut source)
    + "Ge77Rw")  #162 (line in Coconut source)
_NONE = f"eyJhbGciOiJub25lIn0.{_BODY}."  #164 (line in Coconut source)


# Keys:


@pytest.mark.parametrize("text", [_RSA, _EC, _OCT, _ED, _CERTIFIED])  #170 (line in Coconut source)
def test_keys_round_trip(text):  #171 (line in Coconut source)
    key = _key(text)  #172 (line in Coconut source)
    assert A.eitherDecode(JWK, A.encode(key)) == Right(key)  #173 (line in Coconut source)
    assert A.decode(A.Value, A.encode(key)) == A.decode(A.Value, text)  #174 (line in Coconut source)



def test_key_sets():  #177 (line in Coconut source)
    keys = T.cast(T.Any, A.eitherDecode(JWKSet, _KEYS)).x  #178 (line in Coconut source)
    assert [(key.jwkKid, key.jwkUse, key.jwkAlg) for key in keys.keys] == [  #179 (line in Coconut source)
        (Just("1"), Just(Enc()), nothing),  #180 (line in Coconut source)
        (Just("2011-04-29"), nothing, Just(JWSAlg(RS256())))]  #181 (line in Coconut source)
    assert A.decode(A.Value, A.encode(keys)) == A.decode(A.Value, _KEYS)  #183 (line in Coconut source)
    assert mappend(keys, JWKSet([])) == keys  #184 (line in Coconut source)



def _material(text: str) -> T.Any:  #187 (line in Coconut source)
    return _key(text).jwkMaterial  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_material)  #187 (line in Coconut source)


def test_secrets_are_hidden():  #190 (line in Coconut source)
    shown = [show(_key(text)) + repr(_key(text)) for text in (_RSA, _EC, _ED, _OCT)]  #191 (line in Coconut source)
    assert not any(  #192 (line in Coconut source)
        (str(secret) in text  #193 (line in Coconut source)
        for text in shown  #194 (line in Coconut source)
        for secret in (  #195 (line in Coconut source)
            _material(_EC).ec.ecD.x,  #196 (line in Coconut source)
            _material(_RSA).rsa.rsaPrivateKeyParameters.x.rsaD,  #197 (line in Coconut source)
            _material(_ED).okp.ed25519_secret.x.hex(),  #198 (line in Coconut source)
            _material(_OCT).oct.octK.hex())))  #199 (line in Coconut source)
    public = asPublicKey(_key(_RSA))  #202 (line in Coconut source)
    assert public.__fmap__(lambda key: "d" in T.cast(A.Object, A.toJSON(key)).items) == Just(  #203 (line in Coconut source)
        False)  #204 (line in Coconut source)
    assert asPublicKey(_key(_OCT)) == nothing  #206 (line in Coconut source)



def test_bad_keys():  #209 (line in Coconut source)
    def reason(text: str) -> str:  #210 (line in Coconut source)
        return T.cast(T.Any, A.eitherDecode(JWK, text)).x  #210 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reason, None, lambda: {"str": lambda: str})  #210 (line in Coconut source)


    assert "missing" in reason("{}")  #212 (line in Coconut source)
    assert "unsupported" in reason('{"kty":"XYZ"}')  #213 (line in Coconut source)
    assert "not on specified curve" in reason(_EC.replace('"x":"f8', '"x":"f9'))  #214 (line in Coconut source)
    assert "octets" in reason('{"kty":"EC","crv":"P-256","x":"AA","y":"AA"}')  #215 (line in Coconut source)
    assert "base64url" in reason('{"kty":"oct","k":"AA=="}')  #216 (line in Coconut source)
    assert "unrecognised" in reason('{"kty":"OKP","crv":"Ed1","x":"AA"}')  #217 (line in Coconut source)
    assert "PublicKeySizeInvalid" in reason('{"kty":"OKP","crv":"X25519","x":"AA"}')  #218 (line in Coconut source)



def test_thumbprints():  #221 (line in Coconut source)
    _, key = T.cast(T.Any, A.eitherDecode(JWKSet, _KEYS)).x.keys  #222 (line in Coconut source)
    assert base64url(thumbprint(SHA256(), key)) == (  #223 (line in Coconut source)
        "NzbLsXh8uDCcd-6MNwXF4W_7noWXFZAfHkxZsRGC9Xs")  #224 (line in Coconut source)
    assert base64url(thumbprint(SHA256(), _key(_ED))) == (  #226 (line in Coconut source)
        "kPrK_qmxVWaYVA9wwBF6Iuo3vVzz7TxHCTwXBygrS4k")  #227 (line in Coconut source)



def test_certificates():  #231 (line in Coconut source)
    certificate, key = base64.b64decode(_CERTIFICATE), _key(_CERTIFIED)  #232 (line in Coconut source)
    with_x5c = key._replace(jwkX5c=Just([certificate,]))  #233 (line in Coconut source)
    assert setJWKX5c(Just([certificate,]), key) == Just(with_x5c)  #234 (line in Coconut source)
    assert setJWKX5c(nothing, with_x5c) == Just(key)  #235 (line in Coconut source)
    assert setJWKX5c(Just([certificate,]), _key(_RSA)) == nothing  #236 (line in Coconut source)
    assert A.eitherDecode(JWK, A.encode(with_x5c)) == Right(with_x5c)  #237 (line in Coconut source)
    assert (isinstance)(A.eitherDecode(  #238 (line in Coconut source)
        JWK, A.encode(_key(_RSA)._replace(jwkX5c=Just([certificate,])))),  #239 (line in Coconut source)
        Left)  #240 (line in Coconut source)
    assert (isinstance)(fromX509Certificate(b"nothing"), Left)  #241 (line in Coconut source)



def test_algorithms():  #244 (line in Coconut source)
    assert [bestJWSAlg(_key(text)) for text in (_RSA, _EC, _OCT, _ED)] == [  #245 (line in Coconut source)
        Right(PS512()), Right(ES256()), Right(HS512()), Right(EdDSA())]  #246 (line in Coconut source)
    assert negotiateJWSAlg(_key(_RSA), [RS256(), ES256()]) == Right(RS256())  #248 (line in Coconut source)
    assert (isinstance)(negotiateJWSAlg(_key(_EC), [RS256(),]), Left)  #249 (line in Coconut source)
    assert bestJWSAlg(_key(_SMALL_RSA)) == Left(KeySizeTooSmall())  #250 (line in Coconut source)
    assert checkJWK(fromOctets(b"short")) == Left(KeySizeTooSmall())  #251 (line in Coconut source)
    assert checkJWK(_key(_OCT)) == Right(())  #252 (line in Coconut source)


# Signatures:



@pytest.mark.parametrize(  #258 (line in Coconut source)
    "token, key", [(_HS256, _OCT), (_RS256, _RSA), (_ES256, _EC)])  #259 (line in Coconut source)
def test_examples(token, key):  #261 (line in Coconut source)
    jws = _run(decodeCompact(CompactJWS, token)).x  #262 (line in Coconut source)
    assert encodeCompact(jws) == token  #263 (line in Coconut source)
    assert _run(verifyJWS_(_key(key), jws)) == Right(jws.payload)  #264 (line in Coconut source)
    assert _run(verifyJWS_(JWKSet([_key(_ED), _key(key)]), jws)) == Right(jws.payload)  #265 (line in Coconut source)
    assert _run(verifyJWS_(_key(_ED), jws)) == Left(JWSInvalidSignature())  #266 (line in Coconut source)
    assert _run(verifyJWS_(JWKSet([]), jws)) == Left(NoUsableKeys())  #267 (line in Coconut source)
    changed = jws._replace(payload=jws.payload + b" ")  #268 (line in Coconut source)
    assert _run(verifyJWS_(_key(key), changed)) == Left(JWSInvalidSignature())  #269 (line in Coconut source)
    # (an algorithm that isn't allowed doesn't count)
    none = defaultValidationSettings._replace(algorithms=frozenset())  #271 (line in Coconut source)
    assert _run(verifyJWS(none, _key(key), jws)) == Left(JWSNoSignatures())  #272 (line in Coconut source)



def test_same_signatures():  #275 (line in Coconut source)
    message = f"eyJhbGciOiJSUzI1NiJ9.{_BODY}".encode()  #276 (line in Coconut source)
    assert _run(sign(RS256(), _key(_RSA).jwkMaterial, message)).__fmap__(base64url) == (  #277 (line in Coconut source)
        Right(_RS256.split(".")[2]))  #278 (line in Coconut source)
    ed_message = b"eyJhbGciOiJFZERTQSJ9.RXhhbXBsZSBvZiBFZDI1NTE5IHNpZ25pbmc"  #280 (line in Coconut source)
    assert _run(sign(EdDSA(), _key(_ED).jwkMaterial, ed_message)).__fmap__(((lambda _coconut_obj: _coconut_obj.hex()) if TYPE_CHECKING else _coconut.operator.methodcaller("hex"))) == Right(  #281 (line in Coconut source)
        "860c98d2297f3060a33f42739672d61b53cf3adefed3d3c672f320dc021b411e"  #282 (line in Coconut source)
        + "9d59b8628dc351e248b88b29468e0e41855b0fb7d83bb15be902bfccb8cd0a02")  #283 (line in Coconut source)



def test_unsecured():  #287 (line in Coconut source)
    jws = _run(decodeCompact(CompactJWS, _NONE)).x  #288 (line in Coconut source)
    assert jws == _run(signJWS(  #289 (line in Coconut source)
        jws.payload, Identity((newJWSHeaderProtected(Unsecured()), _key(_OCT)))  #290 (line in Coconut source)
        )).x  #291 (line in Coconut source)
    assert _run(verifyJWS_(_key(_OCT), jws)) == Left(JWSNoSignatures())  #292 (line in Coconut source)
    settings = ValidationSettings(frozenset([Unsecured(),]), AllValidated())  #293 (line in Coconut source)
    assert _run(verifyJWS(settings, JWKSet([]), jws)) == Right(jws.payload)  #294 (line in Coconut source)



_PARAMS = [  #297 (line in Coconut source)
    *[ECGenParam(crv) for crv in (P_256(), P_384(), P_521(), Secp256k1())],  #298 (line in Coconut source)
    *[OKPGenParam(crv) for crv in (Ed25519(), Ed448())],  #299 (line in Coconut source)
    OctGenParam(32),  #300 (line in Coconut source)
    OctGenParam(64)]  #301 (line in Coconut source)


@pytest.mark.parametrize("param", _PARAMS, ids=show)  #305 (line in Coconut source)
def test_new_keys(param):  #306 (line in Coconut source)
    key = unIO(genJWK(param))  #307 (line in Coconut source)
    header = _run(makeJWSHeader(key)).x  #308 (line in Coconut source)
    jws = _run(signJWS(b"hi", Identity((header, key)))).x  #309 (line in Coconut source)
    public = T.cast(T.Any, (maybe)(key, ident, asPublicKey(key)))  #310 (line in Coconut source)
    again = A.eitherDecode(JWK, A.encode(public)).x  #311 (line in Coconut source)
    assert _run(verifyJWS_(again, jws)) == Right(b"hi")  #312 (line in Coconut source)
    other = unIO(genJWK(param))  #313 (line in Coconut source)
    assert _run(verifyJWS_(other, jws)) == Left(JWSInvalidSignature())  #314 (line in Coconut source)



def test_agreement_keys():  #317 (line in Coconut source)
    keys = [unIO(genJWK(OKPGenParam(crv))) for crv in (X25519(), X448())]  #318 (line in Coconut source)
    assert [A.eitherDecode(JWK, A.encode(key)) for key in keys] == list(map(Right, keys))  #319 (line in Coconut source)
    assert all(((isinstance)(bestJWSAlg(key), Left) for key in keys))  #320 (line in Coconut source)
    assert all(  #321 (line in Coconut source)
        ((isinstance)(_run(signJWS(b"", [(newJWSHeaderProtected(EdDSA()), key),])), Left)  #322 (line in Coconut source)
        for key in keys))  #323 (line in Coconut source)



def test_wrong_keys():  #327 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def signed(alg: Alg, key: str) -> T.Any:  #328 (line in Coconut source)
        return _coconut_tail_call_of(_run)(signJWS(  #328 (line in Coconut source)
            b"", Identity((newJWSHeaderProtected(alg), _key(key)))))  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed, None, lambda: {"Alg": lambda: Alg, "str": lambda: str, "T": lambda: T})  #328 (line in Coconut source)


    assert signed(RS256(), _SMALL_RSA) == Left(KeySizeTooSmall())  #332 (line in Coconut source)
    assert signed(HS256(), _RSA) == Left(AlgorithmMismatch(  #333 (line in Coconut source)
        "HS256 cannot be used with RSA key"))  #334 (line in Coconut source)
    assert signed(ES384(), _EC) == Left(AlgorithmMismatch(  #336 (line in Coconut source)
        "ES384 cannot be used with ECDSA (P_256) key"))  #337 (line in Coconut source)
    public = A.encode(T.cast(T.Any, asPublicKey(_key(_EC))).x).decode()  #339 (line in Coconut source)
    assert signed(ES256(), public) == Left(KeyMismatch("not an EC private key"))  #340 (line in Coconut source)



def test_json():  #343 (line in Coconut source)
    general = T.cast(T.Any, A.eitherDecode(GeneralJWS, _TWO)).x  #344 (line in Coconut source)
    assert [s.header.kid.x.param for s in general.signatures] == [  #345 (line in Coconut source)
        "2010-12-29", "e9bc097a-ce51-4036-9562-d2ade882db0d"]  #346 (line in Coconut source)
    assert A.decode(A.Value, A.encode(general)) == A.decode(A.Value, _TWO)  #348 (line in Coconut source)
    both, one = JWKSet([_key(_RSA), _key(_EC)]), _key(_EC)  #349 (line in Coconut source)
    assert _run(verifyJWS_(both, general)) == Right(general.payload)  #350 (line in Coconut source)
    assert _run(verifyJWS_(one, general)) == Left(JWSInvalidSignature())  #351 (line in Coconut source)
    any_of = defaultValidationSettings._replace(validationPolicy=AnyValidated())  #352 (line in Coconut source)
    assert _run(verifyJWS(any_of, one, general)) == Right(general.payload)  #353 (line in Coconut source)
    assert _run(verifyJWS(any_of, _key(_OCT), general)) == Left(JWSNoValidSignatures())  #354 (line in Coconut source)

    flat = A.encode(general._replace(signatures=[general.signatures[1],]))  #356 (line in Coconut source)
    flattened = T.cast(T.Any, A.eitherDecode(FlattenedJWS, flat)).x  #357 (line in Coconut source)
    assert A.encode(flattened) == flat  #358 (line in Coconut source)
    assert _run(verifyJWS_(one, flattened)) == Right(general.payload)  #359 (line in Coconut source)
    assert A.eitherDecode(GeneralJWS, flat) == (  #360 (line in Coconut source)
        Right(general._replace(signatures=[general.signatures[1],])))  #361 (line in Coconut source)
    assert (isinstance)(A.eitherDecode(FlattenedJWS, _TWO), Left)  #363 (line in Coconut source)
    # (which can't have a header that isn't protected)
    assert "not supported" in T.cast(T.Any, A.eitherDecode(CompactJWS, flat)).x  #365 (line in Coconut source)



@_coconut_tco  #368 (line in Coconut source)
def _header(text: str) -> T.Any:  #368 (line in Coconut source)
    return _coconut_tail_call_of(A.eitherDecode(  #369 (line in Coconut source)
        FlattenedJWS, '{"payload":"","signature":"",' + text + "}"  #370 (line in Coconut source)
        ).__fmap__)(((lambda _coconut_obj: _coconut_obj.signature.header) if TYPE_CHECKING else _coconut.operator.attrgetter("signature.header")))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #368 (line in Coconut source)


def _protected(text: str) -> str:  #374 (line in Coconut source)
    return f'"protected":"{base64url(text.encode())}"'  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_protected)  #374 (line in Coconut source)


def test_headers():  #377 (line in Coconut source)
    assert _header('"header":{"alg":"none"}') == Right(  #378 (line in Coconut source)
        JWSHeader(newHeaderParamUnprotected(Unsecured())))  #379 (line in Coconut source)
    assert "duplicate" in _header(  #381 (line in Coconut source)
        _protected('{"kid":""}') + ',"header":{"alg":"none","kid":""}'  #382 (line in Coconut source)
        ).x  #383 (line in Coconut source)
    assert "missing required" in _header('"header":{}').x  #384 (line in Coconut source)
    alg = ',"header":{"alg":"none"}'  #385 (line in Coconut source)
    assert "reserved" in _header(_protected('{"crit":["kid"],"kid":""}') + alg).x  #386 (line in Coconut source)
    assert "not understood" in _header(_protected('{"crit":["foo"],"foo":""}') + alg).x  #387 (line in Coconut source)
    assert "empty" in _header(_protected('{"crit":[]}') + alg).x  #388 (line in Coconut source)
    assert "must be protected" in _header('"header":{"alg":"none","crit":["foo"]}').x  #389 (line in Coconut source)
    # padding isn't allowed
    assert (isinstance)(A.eitherDecode(FlattenedJWS, '{"payload":"AA=="}'), Left)  #391 (line in Coconut source)



def test_raw_headers():  #394 (line in Coconut source)
    # a header is signed as it was written, not as it would be written again
    text = '{"kid":"0",  "alg":"HS256"}'  #396 (line in Coconut source)
    message = f"{base64url(text.encode())}.{base64url(b'hi')}".encode()  #397 (line in Coconut source)
    signature = _run(sign(HS256(), _key(_OCT).jwkMaterial, message)).x  #398 (line in Coconut source)
    token = f"{message.decode()}.{base64url(signature)}"  #399 (line in Coconut source)
    jws = _run(decodeCompact(CompactJWS, token)).x  #400 (line in Coconut source)
    assert encodeCompact(jws) == token  #401 (line in Coconut source)
    assert _run(verifyJWS_(_key(_OCT), jws)) == Right(b"hi")  #402 (line in Coconut source)



def test_compact_errors():  #405 (line in Coconut source)
    assert _run(decodeCompact(CompactJWS, "a.b")) == Left(CompactDecodeFailure(  #406 (line in Coconut source)
        CompactInvalidNumberOfParts(InvalidNumberOfParts(3, 2))))  #407 (line in Coconut source)
    assert (isinstance)(_run(decodeCompact(CompactJWS, b"\xff..")), Left)  #409 (line in Coconut source)
    assert (isinstance)(_run(decodeCompact(CompactJWS, "!.a.b")).x, JSONDecodeError)  #410 (line in Coconut source)



class Named(_coconut.NamedTuple("Named", [("keys", 'T.Mapping[str, JWK]')])):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('keys',)  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        keys: T.Mapping[str, JWK]  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)

    @_coconut_tco  #414 (line in Coconut source)
    def __getVerificationKeys__(self, header: JWSHeader, payload: bytes) -> JOSE[_coconut.typing.Sequence[JWK]]:  #414 (line in Coconut source)
        _coconut_case_match_to_0 = header.kid  #415 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #416 (line in Coconut source)
            name = _coconut.unmatched  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #416 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #416 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, HeaderParam if TYPE_CHECKING or _coconut_type(HeaderParam) is _coconut_type else _coconut_checkable(HeaderParam)):  #416 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, HeaderParam, 'HeaderParam', 2)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_2[1]  #416 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_0:  #416 (line in Coconut source)
            name = _coconut_match_set_name_name  #416 (line in Coconut source)
        if _coconut_case_match_check_0 and not (name in self.keys):  #416 (line in Coconut source)
            _coconut_case_match_check_0 = False  #416 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #416 (line in Coconut source)
            if TYPE_CHECKING:  #416 (line in Coconut source)
                assert name in self.keys  #416 (line in Coconut source)
            return _coconut_tail_call_of(JOSE.__pure__)([self.keys[name],])  #417 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #418 (line in Coconut source)
            return _coconut_tail_call_of(JOSE.__pure__)([])  #419 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #419 (line in Coconut source)

def test_store():  #422 (line in Coconut source)
    key = _key(_EC)._replace(jwkKid=Just("mine"))  #423 (line in Coconut source)
    store = Named(frozendict(mine=key, other=_key(_RSA)))  #424 (line in Coconut source)
    jws = _run(signJWS(b"x", Identity((_run(makeJWSHeader(key)).x, key)))).x  #425 (line in Coconut source)
    assert jws.signature.header.kid == Just(HeaderParam(RequiredProtection(), "mine"))  #426 (line in Coconut source)
    assert _run(verifyJWS_(store, jws)) == Right(b"x")  #427 (line in Coconut source)
    assert _run(verifyJWS_(Named(frozendict()), jws)) == Left(NoUsableKeys())  #428 (line in Coconut source)


# Tokens:



_CLAIMS = addClaim("http://example.com/is_root", True, ClaimsSet(  #434 (line in Coconut source)
    claimIss=stringOrUri("joe"), claimExp=Just(NumericDate(_utc(2011, 3, 22, 18, 43)))))  #435 (line in Coconut source)

_ANYONE = defaultJWTValidationSettings(const(True))  #438 (line in Coconut source)


class Root(_coconut.NamedTuple("Root", [("claims", 'ClaimsSet'), ("root", 'bool')])):  #441 (line in Coconut source)
    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ('claims', 'root')  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        claims: ClaimsSet  #441 (line in Coconut source)
        root: bool  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (claims, root,) = _coconut.data_field_getters(2)  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)

    def __claimsSet__(self) -> ClaimsSet:  #442 (line in Coconut source)
        return self.claims  #442 (line in Coconut source)


    @staticmethod  #444 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def __parseJSON__(v: A.Value) -> T.Any:  #445 (line in Coconut source)
        return _coconut_tail_call_of(ClaimsSet.__parseJSON__(v).__fmap__)(lambda claims: Root(  #446 (line in Coconut source)
            claims,  #447 (line in Coconut source)
            claims.unregisteredClaims["http://example.com/is_root"] == A.Bool(True)))  #448 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('claims', 'root'))  #446 (line in Coconut source)

def test_tokens():  #452 (line in Coconut source)
    key = _key(_OCT)  #453 (line in Coconut source)
    jwt = _run(decodeCompact(SignedJWT, _HS256)).x  #454 (line in Coconut source)
    early, late = _utc(2010, 1, 1), _utc(2012, 1, 1)  #455 (line in Coconut source)
    assert _run(verifyClaimsAt(_ANYONE, key, early, jwt)) == Right(_CLAIMS)  #456 (line in Coconut source)
    assert _run(verifyJWTAt(Root, _ANYONE, key, early, jwt)) == Right(  #457 (line in Coconut source)
        Root(_CLAIMS, True))  #458 (line in Coconut source)
    assert _run(verifyClaimsAt(_ANYONE, key, late, jwt)) == Left(JWTExpired())  #460 (line in Coconut source)
    assert _run(verifyClaims(_ANYONE, key, jwt)) == Left(JWTExpired())  #461 (line in Coconut source)
    # (the signature comes first)
    assert _run(verifyClaimsAt(_ANYONE, _key(_EC), late, jwt)) == Left(  #463 (line in Coconut source)
        JWSInvalidSignature())  #464 (line in Coconut source)
    assert _run(unsafeGetJWTClaimsSet(jwt)) == Right(_CLAIMS)  #466 (line in Coconut source)
    no_claims = _run(signJWT(key, newJWSHeaderProtected(HS256()), "text")).x  #467 (line in Coconut source)
    assert (isinstance)(_run(verifyClaims(_ANYONE, key, no_claims)).x, (  #468 (line in Coconut source)
        JWTClaimsSetDecodeError))  #469 (line in Coconut source)



@do  #473 (line in Coconut source)
@_coconut_lazy_annotated  #474 (line in Coconut source)
async def _round_trip(key: JWK, now: UTCTime, claims: ClaimsSet) -> JOSE[ClaimsSet]:  #474 (line in Coconut source)
    header = await makeJWSHeader(key)  #475 (line in Coconut source)
    token = await signClaims(key, header, claims)  #476 (line in Coconut source)
    jwt = await decodeCompact(SignedJWT, encodeCompact(token))  #477 (line in Coconut source)
    return verifyClaimsAt(_ANYONE, key, now, jwt)  #478 (line in Coconut source)



@pytest.mark.parametrize("now", [  #481 (line in Coconut source)
    unIO(getCurrentTime), _utc(2027, 1, 1), addUTCTime(0.779303, _utc(2027, 1, 1))])  #482 (line in Coconut source)
@_coconut_lazy_annotated  #484 (line in Coconut source)
def test_sign_claims(now: UTCTime):  #484 (line in Coconut source)
    claims = ClaimsSet(  #485 (line in Coconut source)
        stringOrUri("https://example.com/"),  #486 (line in Coconut source)
        stringOrUri("me"),  #487 (line in Coconut source)
        Just(Audience([Arbitrary("a"), Arbitrary("b")])),  #488 (line in Coconut source)
        Just(NumericDate(addUTCTime(nominalDay, now))),  #489 (line in Coconut source)
        Just(NumericDate(now)),  #490 (line in Coconut source)
        Just(NumericDate(now)),  #491 (line in Coconut source)
        Just("1"),  #492 (line in Coconut source)
        frozendict(more=A.toJSON([1, 2])))  #493 (line in Coconut source)
    assert _run(_round_trip(_key(_EC), now, claims)) == Right(claims)  #495 (line in Coconut source)



@_coconut_tco  #498 (line in Coconut source)
def _validate(  #498 (line in Coconut source)
    claims: ClaimsSet,  #499 (line in Coconut source)
    now: UTCTime,  #500 (line in Coconut source)
    settings: JWTValidationSettings=_ANYONE  #501 (line in Coconut source)
    ) -> T.Any:  #502 (line in Coconut source)
    return _coconut_tail_call_of((either))(ident, const("ok"), validateClaimsSetAt(settings, now, claims))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validate)  #498 (line in Coconut source)


def test_times():  #505 (line in Coconut source)
    @_coconut_tco  #506 (line in Coconut source)
    def skewed(seconds: int) -> JWTValidationSettings:  #506 (line in Coconut source)
        return _coconut_tail_call_of(_ANYONE._replace)(allowedSkew=secondsToNominalDiffTime(seconds))  #507 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewed, None, lambda: {"int": lambda: int, "JWTValidationSettings": lambda: JWTValidationSettings})  #506 (line in Coconut source)


    at = _utc(2011, 3, 22, 18, 43)  #509 (line in Coconut source)
    after, before = addUTCTime(1, at), addUTCTime(-2, at)  #510 (line in Coconut source)
    exp = ClaimsSet(claimExp=Just(NumericDate(at)))  #511 (line in Coconut source)
    assert [_validate(exp, t) for t in (before, at, after)] == [  #512 (line in Coconut source)
        "ok", JWTExpired(), JWTExpired()]  #513 (line in Coconut source)
    assert [_validate(exp, after, skewed(n)) for n in (1, 2, 3, -2)] == [  #515 (line in Coconut source)
        JWTExpired(), "ok", "ok", "ok"]  #516 (line in Coconut source)
    nbf = ClaimsSet(claimNbf=Just(NumericDate(at)))  #518 (line in Coconut source)
    assert [_validate(nbf, t) for t in (before, at, after)] == [  #519 (line in Coconut source)
        JWTNotYetValid(), "ok", "ok"]  #520 (line in Coconut source)
    assert [_validate(nbf, before, skewed(n)) for n in (1, 2, -2)] == [  #522 (line in Coconut source)
        JWTNotYetValid(), "ok", "ok"]  #523 (line in Coconut source)
    iat = ClaimsSet(claimIat=Just(NumericDate(at)))  #525 (line in Coconut source)
    assert [_validate(iat, t) for t in (before, at, after)] == [  #526 (line in Coconut source)
        JWTIssuedAtFuture(), "ok", "ok"]  #527 (line in Coconut source)
    assert _validate(iat, before, _ANYONE._replace(checkIssuedAt=False)) == "ok"  #529 (line in Coconut source)
    assert _validate(iat, before, skewed(2)) == "ok"  #530 (line in Coconut source)



def test_people():  #533 (line in Coconut source)
    now, baz = _utc(2001, 1, 1), Arbitrary("baz")  #534 (line in Coconut source)
    me = defaultJWTValidationSettings((_coconut_complex_partial(_coconut.operator.eq, {1: baz}, 2, ())))  #535 (line in Coconut source)

    @_coconut_tco  #537 (line in Coconut source)
    def aud(*names: str) -> ClaimsSet:  #537 (line in Coconut source)
        return _coconut_tail_call_of(ClaimsSet)(claimAud=Just(Audience(list(map(Arbitrary, names)))))  #538 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(aud, None, lambda: {"str": lambda: str, "ClaimsSet": lambda: ClaimsSet})  #537 (line in Coconut source)


    assert [_validate(aud(*names), now, me) for names in (  #540 (line in Coconut source)
        ("foo", "bar"), ("foo", "baz"), ()  #541 (line in Coconut source)
        )] == [JWTNotInAudience(), "ok", JWTNotInAudience()]  #542 (line in Coconut source)
    from_baz = _ANYONE._replace(issuerPredicate=(_coconut_complex_partial(_coconut.operator.eq, {1: baz}, 2, ())))  #543 (line in Coconut source)
    assert [  #544 (line in Coconut source)
        _validate(ClaimsSet(claimIss=stringOrUri(name)), now, from_baz)  #545 (line in Coconut source)
        for name in ("baz", "bar")  #546 (line in Coconut source)
        ] == ["ok", JWTNotInIssuer()]  #547 (line in Coconut source)
    assert _validate(emptyClaimsSet, now, from_baz) == "ok"  #548 (line in Coconut source)
    assert A.encode(aud("foo")) == b'{"aud":"foo"}'  #549 (line in Coconut source)
    assert A.decode(ClaimsSet, b'{"aud":"foo"}') == Just(aud("foo"))  #550 (line in Coconut source)



def test_claim_json():  #553 (line in Coconut source)
    assert A.decode(StringOrURI, '"foo"') == Just(Arbitrary("foo"))  #554 (line in Coconut source)
    assert A.decode(StringOrURI, '"http://example.com"').__fmap__(stringOrUriText) == (  #555 (line in Coconut source)
        Just("http://example.com"))  #556 (line in Coconut source)
    assert [A.decode(StringOrURI, s) for s in ('":"', "1")] == [nothing,] * 2  #558 (line in Coconut source)
    assert A.decode(NumericDate, "0") == Just(NumericDate(_utc(1970, 1, 1)))  #559 (line in Coconut source)
    assert A.decode(NumericDate, "1382245921.5") == Just(  #560 (line in Coconut source)
        NumericDate(addUTCTime(0.5, _utc(2013, 10, 20, 5, 12, 1))))  #561 (line in Coconut source)
    assert A.encode(NumericDate(_utc(2013, 10, 20, 5, 12, 1))) == b"1382245921"  #563 (line in Coconut source)
    assert [A.decode(NumericDate, s) for s in ('"x"', "1e99", "1e999999999")] == (  #564 (line in Coconut source)
        [nothing,] * 3)  #565 (line in Coconut source)
