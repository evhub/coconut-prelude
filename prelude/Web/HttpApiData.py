#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x51758cd1

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Web/HttpApiData.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.HttpApiData (the http-api-data package): values as pieces of URLs, query
parameters, and headers.

    toUrlPiece(True) == "true"
    parseUrlPiece(bool, "false") == Right(False)
    parseQueryParams(Int8, ["127", "255"])
    # Left("out of bounds: `255' (should be between -128 and 127)")

What Haskell infers the type to be is given first. To say how your own types
are written, define __toUrlPiece__ (and __toQueryParam__ or __toHeader__, if
those are different) and __parseUrlPiece__, a class or static method from a
str to an Either[str, ...]. Data types with no fields, as in
union Color: ..., can use parseBoundedUrlPiece.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import re as _re  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
from fractions import Fraction as _Fraction  #19 (line in Coconut source)

from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.enum import enumFromTo  #22 (line in Coconut source)
from prelude.base.enum import maxBound  #22 (line in Coconut source)
from prelude.base.enum import minBound  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #23 (line in Coconut source)
from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.newtype import Wrapper  #25 (line in Coconut source)
from prelude.base.show import show  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import either  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #28 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #29 (line in Coconut source)
from prelude.Data.Fixed import Pico  #29 (line in Coconut source)
from prelude.Data.Int import FixedInt  #30 (line in Coconut source)
from prelude.Data.Text.Read import Reader  #31 (line in Coconut source)
from prelude.Data.Text.Read import decimal  #31 (line in Coconut source)
from prelude.Data.Text.Read import rational  #31 (line in Coconut source)
from prelude.Data.Text.Read import signed  #31 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #32 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import fromYearMonthValid  #32 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Quarter  #33 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import _quarters  #33 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import fromYearQuarter  #33 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #34 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #34 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import _iso_formats  #35 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #35 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #35 (line in Coconut source)
from prelude.Data.UUID import UUID  #36 (line in Coconut source)
from prelude.Data.UUID import fromText as _uuid_from_text  #36 (line in Coconut source)
from prelude.Data.UUID import toText as _uuid_to_text  #36 (line in Coconut source)
from prelude.Data.Version import Version  #37 (line in Coconut source)
from prelude.Data.Version import parseVersion  #37 (line in Coconut source)
from prelude.Data.Version import showVersion  #37 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncodeBuilder  #38 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #39 (line in Coconut source)
from prelude.Text.Read import readMaybe  #40 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #41 (line in Coconut source)
from prelude.typevars import TypeForm  #42 (line in Coconut source)
from prelude.util import _union_variants  #43 (line in Coconut source)
from prelude.util import field_types  #43 (line in Coconut source)
from prelude.util import type_parts  #43 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #44 (line in Coconut source)
from prelude.Web.Cookie import renderSetCookieBS  #44 (line in Coconut source)


# class ToHttpApiData:


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def toUrlPiece(x: T.Any) -> str:  #50 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #50 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #53 (line in Coconut source)
    def toUrlPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #50 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #50 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #50 (line in Coconut source)
        while True:  #50 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #55 (line in Coconut source)
                    x = _coconut_sentinel  #55 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    if (defines)(x, "__toUrlPiece__"):  #55 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toUrlPiece__"))()  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        _coconut_match_check_0 = False  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #56 (line in Coconut source)
                    x = _coconut_sentinel  #56 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    x = _coconut_match_set_name_x  #56 (line in Coconut source)
                    if (defines)(x, "__toQueryParam__"):  #56 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #56 (line in Coconut source)
                    else:  #56 (line in Coconut source)
                        _coconut_match_check_0 = False  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    if type(x) is tuple and not x:  #57 (line in Coconut source)

                        return "_"  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        _coconut_match_check_0 = False  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #58 (line in Coconut source)
                    x = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, str):  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)

                    return str(x)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #59 (line in Coconut source)
                    x = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, bool):  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    return _coconut_tail_call_of(str(x).lower)()  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                    x = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, bytes):  #60 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    x = _coconut_match_set_name_x  #60 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)()  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #61 (line in Coconut source)
                    x = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Just):  #61 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    x = _coconut_match_set_name_x  #61 (line in Coconut source)

                    return "just " + toUrlPiece(x)  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #62 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)

                    return "nothing"  #62 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                    x = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #63 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    x = _coconut_match_set_name_x  #63 (line in Coconut source)

                    return "left " + toUrlPiece(x)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                    x = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #64 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    x = _coconut_match_set_name_x  #64 (line in Coconut source)

                    return "right " + toUrlPiece(x)  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
                    x = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, SetCookie):  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)

                    return _coconut_tail_call_of(toHeader(x).decode)("utf-8", "replace")  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                    x = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Version):  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)

                    return _coconut_tail_call_of(showVersion)(x)  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                    x = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, UUID):  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)

                    return _coconut_tail_call_of(_uuid_to_text)(x)  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                    x = _coconut_sentinel  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, NominalDiffTime):  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)

                    return _coconut_tail_call_of(show)(Pico(nominalDiffTimeToSeconds(x)))  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if TYPE_CHECKING:  #69 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
                    x = _coconut_sentinel  #69 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                    if type(x) in _iso_formats:  #69 (line in Coconut source)

                        return _coconut_tail_call_of(iso8601Show)(x)  #69 (line in Coconut source)
                    else:  #69 (line in Coconut source)
                        _coconut_match_check_0 = False  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                    x = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Wrapper):  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)

                    try:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = toUrlPiece is _coconut_recursive_func_0  #70 (line in Coconut source)
                    except _coconut.NameError:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = False  #70 (line in Coconut source)
                    if _coconut_tre_check_0:  #70 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #70 (line in Coconut source)
                        continue  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(toUrlPiece)(x.unwrap())  #70 (line in Coconut source)


            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
                    x = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if (isinstance)(x, (int, float, Fixed, Month, Quarter)) or _is_enumeration(type(x)):  #71 (line in Coconut source)

                        return _coconut_tail_call_of(showTextData)(x)  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        _coconut_match_check_0 = False  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
                    x = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)

                    raise TypeError(f"no ToHttpApiData instance for {type(x).__name__}")  #73 (line in Coconut source)



            if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toUrlPiece:', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            return None  #50 (line in Coconut source)

    _coconut_recursive_func_0 = toUrlPiece  #50 (line in Coconut source)



def _is_enumeration(cls: T.Any) -> bool:  #76 (line in Coconut source)
    """Whether it's a type like union Color: ..., or one of its constructors, none of which have fields."""  #77 (line in Coconut source)
    return bool(variants := _variants(cls)) and all((not variant._fields for variant in variants))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #76 (line in Coconut source)


def _variants(cls: T.Any) -> T.List[T.Any]:  #81 (line in Coconut source)
    return list(_union_variants(cls)) or ([cls,] if (hasattr)(cls, "_fields") else [])  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #81 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def toQueryParam(x: T.Any) -> str:  #85 (line in Coconut source)
    """
    toQueryParam :: ToHttpApiData a => a -> Text
    """  #88 (line in Coconut source)
    if (defines)(x, "__toQueryParam__"):  #89 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #89 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece)(x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParam)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def toHeader(x: T.Any) -> bytes:  #92 (line in Coconut source)
    """
    toHeader :: ToHttpApiData a => a -> ByteString
    """  #95 (line in Coconut source)
    if (defines)(x, "__toHeader__"):  #96 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toHeader__"))()  #96 (line in Coconut source)
    if (isinstance)(x, SetCookie):  #97 (line in Coconut source)
        return _coconut_tail_call_of(renderSetCookieBS)(x)  #97 (line in Coconut source)
    if (isinstance)(x, bytes):  #97 (line in Coconut source)
        return x  #97 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece(x).encode)()  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHeader)  #92 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def toEncodedUrlPiece(x: T.Any) -> Builder:  #101 (line in Coconut source)
    """
    toEncodedUrlPiece :: ToHttpApiData a => a -> Builder
    -- with whatever can't be in a URL escaped
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(False, toUrlPiece(x).encode())  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedUrlPiece)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def toEncodedQueryParam(x: T.Any) -> Builder:  #109 (line in Coconut source)
    """
    toEncodedQueryParam :: ToHttpApiData a => a -> Builder
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(True, toQueryParam(x).encode())  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedQueryParam)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def toUrlPieces(xs: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    toUrlPieces :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toUrlPiece, xs)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUrlPieces)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def toQueryParams(xs: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    toQueryParams :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toQueryParam, xs)  #127 (line in Coconut source)


# class FromHttpApiData:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParams)  #123 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def parseUrlPiece(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Either[str, _coconut_typevar_A_0]:  #133 (line in Coconut source)
    """
    parseUrlPiece :: FromHttpApiData a => Text -> Either Text a
    """  #136 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #138 (line in Coconut source)


    return _coconut_tail_call_of(_parse)(_coconut_where_origin_0, _coconut_where_args_0, s)  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPiece)  #133 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _parse(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #141 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #142 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #141 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #143 (line in Coconut source)
                origin = _coconut_sentinel  #143 (line in Coconut source)
                args = _coconut_sentinel  #143 (line in Coconut source)
                s = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #143 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #143 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #143 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #143 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #143 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_24  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #143 (line in Coconut source)
                args = _coconut_match_set_name_args  #143 (line in Coconut source)
                s = _coconut_match_set_name_s  #143 (line in Coconut source)
                if (defines)(origin, "__parseUrlPiece__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseUrlPiece__"))(s, *args)  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_1 = False  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #144 (line in Coconut source)
                origin = _coconut_sentinel  #144 (line in Coconut source)
                args = _coconut_sentinel  #144 (line in Coconut source)
                s = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #144 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #144 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #144 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #144 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #144 (line in Coconut source)
                args = _coconut_match_set_name_args  #144 (line in Coconut source)
                s = _coconut_match_set_name_s  #144 (line in Coconut source)
                if (defines)(origin, "__parseQueryParam__"):  #144 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseQueryParam__"))(s, *args)  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_1 = False  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #145 (line in Coconut source)
                origin = _coconut_sentinel  #145 (line in Coconut source)
                s = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #145 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #145 (line in Coconut source)
                s = _coconut_match_set_name_s  #145 (line in Coconut source)
                if origin in (str, T.Any, object):  #145 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut_match_check_1 = False  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #146 (line in Coconut source)
                s = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #146 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #146 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_29  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                s = _coconut_match_set_name_s  #146 (line in Coconut source)

                if s == "_":  #146 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(())  #146 (line in Coconut source)
                return _coconut_tail_call_of(defaultParseError)(s)  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #147 (line in Coconut source)
                s = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #147 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #147 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_30  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                s = _coconut_match_set_name_s  #147 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode())  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #148 (line in Coconut source)
                s = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #148 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #148 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_31  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                s = _coconut_match_set_name_s  #148 (line in Coconut source)

                return _coconut_tail_call_of(parseBoundedEnumOfI)(bool, toUrlPiece, s)  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #149 (line in Coconut source)
                s = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                if _coconut_match_args[0] == int:  #149 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #149 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_32  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                s = _coconut_match_set_name_s  #149 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(signed(decimal), s)  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #150 (line in Coconut source)
                s = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #150 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #150 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_33  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                s = _coconut_match_set_name_s  #150 (line in Coconut source)

                return _coconut_tail_call_of((bind))(runReader(signed(decimal), s), (lambda n: (  #150 (line in Coconut source)
                    Left(f"underflow: {s} (should be a non-negative integer)") if n < 0 else Right(Natural(n)))))  #151 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #153 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #153 (line in Coconut source)
                origin = _coconut_sentinel  #153 (line in Coconut source)
                s = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #153 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_34  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #153 (line in Coconut source)
                s = _coconut_match_set_name_s  #153 (line in Coconut source)
                if (_is_subclass)(origin, FixedInt):  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bounded)(origin, s)  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut_match_check_1 = False  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #154 (line in Coconut source)
                s = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                if _coconut_match_args[0] == float:  #154 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #154 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_35  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                s = _coconut_match_set_name_s  #154 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(rational, s)  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #155 (line in Coconut source)
                origin = _coconut_sentinel  #155 (line in Coconut source)
                s = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #155 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_36  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #155 (line in Coconut source)
                s = _coconut_match_set_name_s  #155 (line in Coconut source)
                if (_is_subclass)(origin, Fixed):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_exactly)(origin, s)  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_1 = False  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #156 (line in Coconut source)
                s = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                if _coconut_match_args[0] == NominalDiffTime:  #156 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #156 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_37  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                s = _coconut_match_set_name_s  #156 (line in Coconut source)

                return _coconut_tail_call_of(_exactly)(secondsToNominalDiffTime, s)  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #157 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #157 (line in Coconut source)
                s = _coconut_sentinel  #157 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                if _coconut_match_args[0] == Version:  #157 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #157 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_38  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                s = _coconut_match_set_name_s  #157 (line in Coconut source)

                return next(  #157 (line in Coconut source)
                    (Right(v) for v, rest in readP_to_S(parseVersion, s) if not rest), defaultParseError(s))  #158 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #160 (line in Coconut source)
                s = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                if _coconut_match_args[0] == UUID:  #160 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_39  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                s = _coconut_match_set_name_s  #160 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Left("invalid UUID"), Right, _uuid_from_text(s))  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #161 (line in Coconut source)
                s = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                if _coconut_match_args[0] == Month:  #161 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                s = _coconut_match_set_name_s  #161 (line in Coconut source)

                return _coconut_tail_call_of(_parse_month)(s)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #162 (line in Coconut source)
                s = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                if _coconut_match_args[0] == Quarter:  #162 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_41  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                s = _coconut_match_set_name_s  #162 (line in Coconut source)

                return _coconut_tail_call_of(_parse_quarter)(s)  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #163 (line in Coconut source)
                origin = _coconut_sentinel  #163 (line in Coconut source)
                s = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #163 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_42  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #163 (line in Coconut source)
                s = _coconut_match_set_name_s  #163 (line in Coconut source)
                if origin in _iso_formats:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, asTypeOf(iso8601ParseM(origin, s), nothing))  #164 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_1 = False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #165 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #165 (line in Coconut source)
                origin = _coconut_sentinel  #165 (line in Coconut source)
                args = _coconut_sentinel  #165 (line in Coconut source)
                s = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #165 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #165 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #165 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_43  #165 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_44  #165 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #165 (line in Coconut source)
                args = _coconut_match_set_name_args  #165 (line in Coconut source)
                s = _coconut_match_set_name_s  #165 (line in Coconut source)
                if origin is Maybe or origin is Just:  #165 (line in Coconut source)

                    if s[:7].lower() == "nothing":  #166 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(nothing)  #166 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(Just, parseUrlPieceWithPrefix(_arg(args), "Just ", s))  #166 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_1 = False  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #167 (line in Coconut source)
                args = _coconut_sentinel  #167 (line in Coconut source)
                s = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #167 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #167 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #167 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #167 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_47  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                args = _coconut_match_set_name_args  #167 (line in Coconut source)
                s = _coconut_match_set_name_s  #167 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([parseUrlPiece(tp, s) for tp in args if tp is not type(None)])  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #168 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #168 (line in Coconut source)
                args = _coconut_sentinel  #168 (line in Coconut source)
                s = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #168 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #168 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #168 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_48  #168 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_49  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                args = _coconut_match_set_name_args  #168 (line in Coconut source)
                s = _coconut_match_set_name_s  #168 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(  #168 (line in Coconut source)
                    [fmap(Right, parseUrlPieceWithPrefix(_arg(args[1:]), "Right ", s)),  #169 (line in Coconut source)
                    fmap(Left, parseUrlPieceWithPrefix(_arg(args), "Left ", s))])  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                origin = _coconut_sentinel  #172 (line in Coconut source)
                args = _coconut_sentinel  #172 (line in Coconut source)
                s = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #172 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #172 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #172 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_52  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #172 (line in Coconut source)
                args = _coconut_match_set_name_args  #172 (line in Coconut source)
                s = _coconut_match_set_name_s  #172 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #172 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, parseUrlPiece(_arg(tuple(field_types(origin, args).values())), s))  #173 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_1 = False  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #174 (line in Coconut source)
                origin = _coconut_sentinel  #174 (line in Coconut source)
                s = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #174 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_53  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #174 (line in Coconut source)
                s = _coconut_match_set_name_s  #174 (line in Coconut source)
                if _is_enumeration(origin):  #174 (line in Coconut source)

                    return next(  #175 (line in Coconut source)
                        (Right(x) for x in (variant() for variant in _variants(origin)) if toUrlPiece(x).lower() == s.lower()),  #176 (line in Coconut source)
                        defaultParseError(s))  #177 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_1 = False  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #179 (line in Coconut source)
                origin = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #179 (line in Coconut source)

                raise TypeError(f"no FromHttpApiData instance for {getattr(origin, '__name__', origin)}")  #180 (line in Coconut source)



        if _coconut_match_check_1 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse:', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #183 (line in Coconut source)
    return args[0] if args else T.Any  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #183 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #186 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #186 (line in Coconut source)


def _first_that_fits(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #189 (line in Coconut source)
    return next((r for r in results if (isinstance)(r, Right)), results[-1])  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #189 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def runReader(reader: Reader, s: str) -> Either[str, T.Any]:  #193 (line in Coconut source)
    """
    runReader :: Reader a -> Text -> Either Text a
    -- with a reader from Data.Text.Read, which has to read all of it
    """  #197 (line in Coconut source)
    _coconut_case_match_to_0 = reader(s)  #198 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
    if TYPE_CHECKING:  #199 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #199 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #199 (line in Coconut source)
        err = _coconut_sentinel  #199 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #199 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #199 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_54[0]  #199 (line in Coconut source)
            _coconut_case_match_check_0 = True  #199 (line in Coconut source)
    if _coconut_case_match_check_0:  #199 (line in Coconut source)
        err = _coconut_match_set_name_err  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"could not parse: `{s}' ({err})")  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #200 (line in Coconut source)
            x = _coconut_sentinel  #200 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #200 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #200 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_temp_55[0]  #200 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 2) and (_coconut_match_temp_56[1] == ""):  #200 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56[0]  #200 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_0:  #200 (line in Coconut source)
            x = _coconut_match_set_name_x  #200 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #200 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, "")) = Right(x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #200 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #193 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _exactly(convert: _coconut.typing.Callable[[_Fraction], T.Any], s: str) -> Either[str, T.Any]:  #204 (line in Coconut source)
    """A number that a float isn't exact enough for."""  #205 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda _: convert(_Fraction(s)), runReader(rational, s))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #204 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _parse_bounded(tp: T.Any, s: str) -> Either[str, T.Any]:  #209 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(minBound(tp)), int(maxBound(tp))  #214 (line in Coconut source)


    return _coconut_tail_call_of((bind))(runReader(signed(decimal) if _coconut_where_low_0 < 0 else decimal, s), (lambda n: (  #210 (line in Coconut source)
        Right(tp(n)) if _coconut_where_low_0 <= n <=  #211 (line in Coconut source)
        _coconut_where_high_0 else Left(f"out of bounds: `{s}' (should be between {_coconut_where_low_0} and {_coconut_where_high_0})"))))  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_bounded)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _parse_month(s: str) -> Either[str, Month]:  #217 (line in Coconut source)
    _coconut_where_m_0 = _re.fullmatch("(-?[0-9]{4,})-([0-9]{2})", s, _re.ASCII)  #219 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, fromYearMonthValid(int(_coconut_where_m_0[1]), int(_coconut_where_m_0[2])) if _coconut_where_m_0 else nothing)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_month)  #217 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _parse_quarter(s: str) -> Either[str, Quarter]:  #222 (line in Coconut source)
    _coconut_where_m_1 = _re.fullmatch("(-?[0-9]{4,})-[qQ]([1-4])", s, _re.ASCII)  #224 (line in Coconut source)


    if _coconut_where_m_1:  #223 (line in Coconut source)
        return _coconut_tail_call_of(Right)(fromYearQuarter(int(_coconut_where_m_1[1]), _quarters[int(_coconut_where_m_1[2]) - 1]))  #223 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_quarter)  #222 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def parseQueryParam(tp: TypeForm[_coconut_typevar_A_1], s: str) -> Either[str, _coconut_typevar_A_1]:  #227 (line in Coconut source)
    """
    parseQueryParam :: FromHttpApiData a => Text -> Either Text a
    """  #230 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #232 (line in Coconut source)


    if (defines)(_coconut_where_origin_1, "__parseQueryParam__"):  #231 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_1, "__parseQueryParam__"))(s, *_coconut_where_args_1)  #231 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(_coconut_where_origin_1, _coconut_where_args_1, s)  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParam)  #227 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def parseHeader(tp: TypeForm[_coconut_typevar_A_2], s: bytes) -> Either[str, _coconut_typevar_A_2]:  #235 (line in Coconut source)
    """
    parseHeader :: FromHttpApiData a => ByteString -> Either Text a
    """  #238 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #242 (line in Coconut source)


    if (defines)(_coconut_where_origin_2, "__parseHeader__"):  #239 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_2, "__parseHeader__"))(s, *_coconut_where_args_2)  #239 (line in Coconut source)
    if _coconut_where_origin_2 is bytes:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, s))  #240 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_decoded(s), (lambda text: _parse(_coconut_where_origin_2, _coconut_where_args_2, text)))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeader)  #235 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _decoded(s: bytes) -> Either[str, str]:  #245 (line in Coconut source)
    """The text that s is in UTF-8."""  #246 (line in Coconut source)
    decoded = safe_call(s.decode)  #247 (line in Coconut source)
    if decoded.result is None:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"could not decode {show(s)}")  #248 (line in Coconut source)
    return _coconut_tail_call_of(Right)(decoded.result)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #245 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def parseUrlPieces(tp: TypeForm[_coconut_typevar_A_3], xs: T.Any) -> Either[str, T.Any]:  #251 (line in Coconut source)
    """
    parseUrlPieces :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseUrlPiece, tp), xs), Right(()))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieces)  #251 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def parseQueryParams(tp: TypeForm[_coconut_typevar_A_4], xs: T.Any) -> Either[str, T.Any]:  #258 (line in Coconut source)
    """
    parseQueryParams :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseQueryParam, tp), xs), Right(()))  #262 (line in Coconut source)


# Maybe parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParams)  #258 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def parseUrlPieceMaybe(tp: TypeForm[_coconut_typevar_A_5], s: str) -> Maybe[_coconut_typevar_A_5]:  #268 (line in Coconut source)
    """
    parseUrlPieceMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseUrlPiece(tp, s))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceMaybe)  #268 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def parseHeaderMaybe(tp: TypeForm[_coconut_typevar_A_6], s: bytes) -> Maybe[_coconut_typevar_A_6]:  #275 (line in Coconut source)
    """
    parseHeaderMaybe :: FromHttpApiData a => ByteString -> Maybe a
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseHeader(tp, s))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderMaybe)  #275 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def parseQueryParamMaybe(tp: TypeForm[_coconut_typevar_A_7], s: str) -> Maybe[_coconut_typevar_A_7]:  #282 (line in Coconut source)
    """
    parseQueryParamMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseQueryParam(tp, s))  #286 (line in Coconut source)


# Prefix parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamMaybe)  #282 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def parseUrlPieceWithPrefix(tp: TypeForm[_coconut_typevar_A_8], prefix: str, s: str) -> Either[str, _coconut_typevar_A_8]:  #292 (line in Coconut source)
    """
    parseUrlPieceWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    -- whatever case the prefix is in
    """  #296 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #297 (line in Coconut source)
        return _coconut_tail_call_of(parseUrlPiece)(tp, s[len(prefix):])  #297 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceWithPrefix)  #292 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def parseHeaderWithPrefix(tp: TypeForm[_coconut_typevar_A_9], prefix: bytes, s: bytes) -> Either[str, _coconut_typevar_A_9]:  #300 (line in Coconut source)
    """
    parseHeaderWithPrefix :: FromHttpApiData a => ByteString -> ByteString -> Either Text a
    """  #303 (line in Coconut source)
    if s.startswith(prefix):  #304 (line in Coconut source)
        return _coconut_tail_call_of(parseHeader)(tp, s[len(prefix):])  #304 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(show(s))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderWithPrefix)  #300 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def parseQueryParamWithPrefix(tp: TypeForm[_coconut_typevar_A_10], prefix: str, s: str) -> Either[str, _coconut_typevar_A_10]:  #307 (line in Coconut source)
    """
    parseQueryParamWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    """  #310 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #311 (line in Coconut source)
        return _coconut_tail_call_of(parseQueryParam)(tp, s[len(prefix):])  #311 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #311 (line in Coconut source)


# Bounded enumerations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamWithPrefix)  #307 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #317 (line in Coconut source)

def parseBoundedEnumOf(tp: TypeForm[_coconut_typevar_A_11], shown: _coconut.typing.Callable[[T.Any], str], s: str) -> Either[str, _coconut_typevar_A_11]:  #317 (line in Coconut source)
    """
    parseBoundedEnumOf :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- whichever of tp's values is shown as s
    """  #321 (line in Coconut source)
    return next((Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if shown(x) == s), defaultParseError(s))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOf)  #317 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def parseBoundedEnumOfI(tp: TypeForm[_coconut_typevar_A_12], shown: _coconut.typing.Callable[[T.Any], str], s: str) -> Either[str, _coconut_typevar_A_12]:  #325 (line in Coconut source)
    """
    parseBoundedEnumOfI :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- in any case
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(defaultParseError(s)), Right, parseBoundedEnumOf(tp, _coconut_base_compose(shown, (((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), 0, False)), s.lower()))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOfI)  #325 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def parseBoundedTextData(tp: TypeForm[_coconut_typevar_A_13], s: str) -> Either[str, _coconut_typevar_A_13]:  #333 (line in Coconut source)
    """
    parseBoundedTextData :: (Show a, Bounded a, Enum a) => Text -> Either Text a
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, showTextData, s)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedTextData)  #333 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def parseBoundedUrlPiece(tp: TypeForm[_coconut_typevar_A_14], s: str) -> Either[str, _coconut_typevar_A_14]:  #340 (line in Coconut source)
    """
    parseBoundedUrlPiece :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toUrlPiece, s)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedUrlPiece)  #340 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def parseBoundedQueryParam(tp: TypeForm[_coconut_typevar_A_15], s: str) -> Either[str, _coconut_typevar_A_15]:  #347 (line in Coconut source)
    """
    parseBoundedQueryParam :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toQueryParam, s)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedQueryParam)  #347 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #354 (line in Coconut source)

def parseBoundedHeader(tp: TypeForm[_coconut_typevar_A_16], s: bytes) -> Either[str, _coconut_typevar_A_16]:  #354 (line in Coconut source)
    """
    parseBoundedHeader :: (ToHttpApiData a, Bounded a, Enum a) => ByteString -> Either Text a
    """  #357 (line in Coconut source)
    return next((Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if toHeader(x) == s), defaultParseError(show(s)))  #358 (line in Coconut source)


# Helpers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedHeader)  #354 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def defaultParseError(s: str) -> Either[str, T.Any]:  #364 (line in Coconut source)
    """
    defaultParseError :: Text -> Either Text a
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"could not parse: `{s}'")  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParseError)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def parseMaybeTextData(parse: _coconut.typing.Callable[[str], Maybe[T.Any]], s: str) -> Either[str, T.Any]:  #371 (line in Coconut source)
    """
    parseMaybeTextData :: (Text -> Maybe a) -> Text -> Either Text a
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, parse(s))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybeTextData)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def showTextData(x: T.Any) -> str:  #378 (line in Coconut source)
    """
    showTextData :: Show a => a -> Text
    -- in lower case
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(show(x).lower)()  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTextData)  #378 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #386 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def readTextData(tp: TypeForm[_coconut_typevar_A_17], s: str) -> Either[str, _coconut_typevar_A_17]:  #386 (line in Coconut source)
    """
    readTextData :: Read a => Text -> Either Text a
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(parseMaybeTextData)(_coconut_complex_partial(readMaybe, {1: tp}, 2, ()), s)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTextData)  #386 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #393 (line in Coconut source)
if TYPE_CHECKING:  #393 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.typing.Tuple['Either[str, _coconut_typevar_A_18]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #393 (line in Coconut source)
        __match_args__ = ('getLenientData',)  #393 (line in Coconut source)
        def __new__(cls, getLenientData: 'Either[str, _coconut_typevar_A_18]'):  #393 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #393 (line in Coconut source)
        @_coconut.property  #393 (line in Coconut source)
        def getLenientData(self) -> 'Either[str, _coconut_typevar_A_18]':  #393 (line in Coconut source)
            raise _coconut.NotImplementedError()  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.typing.NamedTuple("LenientData", [("getLenientData", 'Either[str, _coconut_typevar_A_18]')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #393 (line in Coconut source)
        __slots__ = ()  #393 (line in Coconut source)
class LenientData(_coconut_data_fields_LenientData[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #393 (line in Coconut source)
    """
    newtype LenientData a = LenientData {getLenientData :: Either Text a}
    -- one that's there, but might not have been possible to parse
    """  #397 (line in Coconut source)

    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('getLenientData',)  #393 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        getLenientData: Either[str, _coconut_typevar_A_18]  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLenientData,) = _coconut.data_field_getters(1)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)

    @staticmethod  #399 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def __parseUrlPiece__(s: str, *args: T.Any) -> Either[str, T.Any]:  #400 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #400 (line in Coconut source)
            LenientData(parseUrlPiece(_arg(args), s)))  #401 (line in Coconut source)


    @staticmethod  #404 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def __parseQueryParam__(s: str, *args: T.Any) -> Either[str, T.Any]:  #405 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #405 (line in Coconut source)
            LenientData(parseQueryParam(_arg(args), s)))  #406 (line in Coconut source)


    @staticmethod  #409 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def __parseHeader__(s: bytes, *args: T.Any) -> Either[str, T.Any]:  #410 (line in Coconut source)
        return _coconut_tail_call_of(Right)(LenientData(parseHeader(_arg(args), s)))  #410 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLenientData',))  #410 (line in Coconut source)

__all__ = [  #413 (line in Coconut source)
    "toUrlPiece",  #414 (line in Coconut source)
    "toQueryParam",  #415 (line in Coconut source)
    "toHeader",  #416 (line in Coconut source)
    "toEncodedUrlPiece",  #417 (line in Coconut source)
    "toEncodedQueryParam",  #418 (line in Coconut source)
    "toUrlPieces",  #419 (line in Coconut source)
    "toQueryParams",  #420 (line in Coconut source)
    "parseUrlPiece",  #421 (line in Coconut source)
    "runReader",  #422 (line in Coconut source)
    "parseQueryParam",  #423 (line in Coconut source)
    "parseHeader",  #424 (line in Coconut source)
    "parseUrlPieces",  #425 (line in Coconut source)
    "parseQueryParams",  #426 (line in Coconut source)
    "parseUrlPieceMaybe",  #427 (line in Coconut source)
    "parseHeaderMaybe",  #428 (line in Coconut source)
    "parseQueryParamMaybe",  #429 (line in Coconut source)
    "parseUrlPieceWithPrefix",  #430 (line in Coconut source)
    "parseHeaderWithPrefix",  #431 (line in Coconut source)
    "parseQueryParamWithPrefix",  #432 (line in Coconut source)
    "parseBoundedEnumOf",  #433 (line in Coconut source)
    "parseBoundedEnumOfI",  #434 (line in Coconut source)
    "parseBoundedTextData",  #435 (line in Coconut source)
    "parseBoundedUrlPiece",  #436 (line in Coconut source)
    "parseBoundedQueryParam",  #437 (line in Coconut source)
    "parseBoundedHeader",  #438 (line in Coconut source)
    "defaultParseError",  #439 (line in Coconut source)
    "parseMaybeTextData",  #440 (line in Coconut source)
    "showTextData",  #441 (line in Coconut source)
    "readTextData",  #442 (line in Coconut source)
    "LenientData"]  #443 (line in Coconut source)
