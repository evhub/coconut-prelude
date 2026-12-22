#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe61e2e32

# Compiled with Coconut version 3.4.0-post_dev20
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
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import _union_variants  #42 (line in Coconut source)
from prelude.util import field_types  #42 (line in Coconut source)
from prelude.util import type_parts  #42 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #43 (line in Coconut source)
from prelude.Web.Cookie import renderSetCookieBS  #43 (line in Coconut source)


# class ToHttpApiData:


if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def toUrlPiece(x: T.Any) -> str:  #49 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #52 (line in Coconut source)
    def toUrlPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #49 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #49 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #49 (line in Coconut source)
        while True:  #49 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #54 (line in Coconut source)
                    x = _coconut_sentinel  #54 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #54 (line in Coconut source)
                    if not _coconut_match_kwargs:  #54 (line in Coconut source)
                        _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)
                    if (defines)(x, "__toUrlPiece__"):  #54 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toUrlPiece__"))()  #54 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        _coconut_match_check_0 = False  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #55 (line in Coconut source)
                    x = _coconut_sentinel  #55 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    if (defines)(x, "__toQueryParam__"):  #55 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        _coconut_match_check_0 = False  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if TYPE_CHECKING:  #56 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #56 (line in Coconut source)
                    x = _coconut_sentinel  #56 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    x = _coconut_match_set_name_x  #56 (line in Coconut source)
                    if type(x) is tuple and not x:  #56 (line in Coconut source)

                        return "_"  #56 (line in Coconut source)
                    else:  #56 (line in Coconut source)
                        _coconut_match_check_0 = False  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    x = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, str):  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)

                    return str(x)  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #58 (line in Coconut source)
                    x = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, bool):  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)

                    return _coconut_tail_call_of(str(x).lower)()  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #59 (line in Coconut source)
                    x = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, bytes):  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)()  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                    x = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Just):  #60 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  #60 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    x = _coconut_match_set_name_x  #60 (line in Coconut source)

                    return "just " + toUrlPiece(x)  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #61 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  #61 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)

                    return "nothing"  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #62 (line in Coconut source)
                    x = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #62 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  #62 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #62 (line in Coconut source)
                            if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    x = _coconut_match_set_name_x  #62 (line in Coconut source)

                    return "left " + toUrlPiece(x)  #62 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                    x = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #63 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  #63 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    x = _coconut_match_set_name_x  #63 (line in Coconut source)

                    return "right " + toUrlPiece(x)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #64 (line in Coconut source)
                    x = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #64 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, SetCookie):  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    x = _coconut_match_set_name_x  #64 (line in Coconut source)

                    return _coconut_tail_call_of(toHeader(x).decode)("utf-8", "replace")  #64 (line in Coconut source)

            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if TYPE_CHECKING:  #65 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
                    x = _coconut_sentinel  #65 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Version):  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)

                    return _coconut_tail_call_of(showVersion)(x)  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                    x = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, UUID):  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    x = _coconut_match_set_name_x  #66 (line in Coconut source)

                    return _coconut_tail_call_of(_uuid_to_text)(x)  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                    x = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, NominalDiffTime):  #67 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    x = _coconut_match_set_name_x  #67 (line in Coconut source)

                    return _coconut_tail_call_of(show)(Pico(nominalDiffTimeToSeconds(x)))  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                    x = _coconut_sentinel  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)
                    if type(x) in _iso_formats:  #68 (line in Coconut source)

                        return _coconut_tail_call_of(iso8601Show)(x)  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_check_0 = False  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if TYPE_CHECKING:  #69 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
                    x = _coconut_sentinel  #69 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Wrapper):  #69 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)

                    try:  #69 (line in Coconut source)
                        _coconut_tre_check_0 = toUrlPiece is _coconut_recursive_func_0  #69 (line in Coconut source)
                    except _coconut.NameError:  #69 (line in Coconut source)
                        _coconut_tre_check_0 = False  #69 (line in Coconut source)
                    if _coconut_tre_check_0:  #69 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #69 (line in Coconut source)
                        continue  #69 (line in Coconut source)
                    else:  #69 (line in Coconut source)
                        return _coconut_tail_call_of(toUrlPiece)(x.unwrap())  #69 (line in Coconut source)


            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if TYPE_CHECKING:  #70 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                    x = _coconut_sentinel  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if (isinstance)(x, (int, float, Fixed, Month, Quarter)) or _is_enumeration(type(x)):  #70 (line in Coconut source)

                        return _coconut_tail_call_of(showTextData)(x)  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        _coconut_match_check_0 = False  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
                if TYPE_CHECKING:  #71 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
                    x = _coconut_sentinel  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)

                    raise TypeError("no ToHttpApiData instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #72 (line in Coconut source)



            if _coconut_match_check_0 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toUrlPiece:', _coconut_match_args)  #49 (line in Coconut source)
            return None  #49 (line in Coconut source)

    _coconut_recursive_func_0 = toUrlPiece  #49 (line in Coconut source)



def _is_enumeration(cls: T.Any) -> bool:  #75 (line in Coconut source)
    """Whether it's a type like union Color: ..., or one of its constructors, none of which have fields."""  #76 (line in Coconut source)
    return bool(variants := _variants(cls)) and all((not variant._fields for variant in variants))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #75 (line in Coconut source)


def _variants(cls: T.Any) -> T.List[T.Any]:  #80 (line in Coconut source)
    return list(_union_variants(cls)) or ([cls,] if (hasattr)(cls, "_fields") else [])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #80 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def toQueryParam(x: T.Any) -> str:  #84 (line in Coconut source)
    """
    toQueryParam :: ToHttpApiData a => a -> Text
    """  #87 (line in Coconut source)
    if (defines)(x, "__toQueryParam__"):  #88 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #88 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece)(x)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParam)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def toHeader(x: T.Any) -> bytes:  #91 (line in Coconut source)
    """
    toHeader :: ToHttpApiData a => a -> ByteString
    """  #94 (line in Coconut source)
    if (defines)(x, "__toHeader__"):  #95 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toHeader__"))()  #95 (line in Coconut source)
    if (isinstance)(x, SetCookie):  #96 (line in Coconut source)
        return _coconut_tail_call_of(renderSetCookieBS)(x)  #96 (line in Coconut source)
    if (isinstance)(x, bytes):  #96 (line in Coconut source)
        return x  #96 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece(x).encode)()  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHeader)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def toEncodedUrlPiece(x: T.Any) -> Builder:  #100 (line in Coconut source)
    """
    toEncodedUrlPiece :: ToHttpApiData a => a -> Builder
    -- with whatever can't be in a URL escaped
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(False, toUrlPiece(x).encode())  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedUrlPiece)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def toEncodedQueryParam(x: T.Any) -> Builder:  #108 (line in Coconut source)
    """
    toEncodedQueryParam :: ToHttpApiData a => a -> Builder
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(True, toQueryParam(x).encode())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedQueryParam)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def toUrlPieces(xs: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    toUrlPieces :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toUrlPiece, xs)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUrlPieces)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def toQueryParams(xs: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    toQueryParams :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toQueryParam, xs)  #126 (line in Coconut source)


# class FromHttpApiData:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParams)  #122 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def parseUrlPiece(tp: T.Any, s: str) -> Either[str, T.Any]:  #132 (line in Coconut source)
    """
    parseUrlPiece :: FromHttpApiData a => Text -> Either Text a
    """  #135 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #137 (line in Coconut source)


    return _coconut_tail_call_of(_parse)(_coconut_where_origin_0, _coconut_where_args_0, s)  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPiece)  #132 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _parse(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #140 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #141 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #140 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #142 (line in Coconut source)
                origin = _coconut_sentinel  #142 (line in Coconut source)
                args = _coconut_sentinel  #142 (line in Coconut source)
                s = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #142 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #142 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #142 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #142 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #142 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_24  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #142 (line in Coconut source)
                args = _coconut_match_set_name_args  #142 (line in Coconut source)
                s = _coconut_match_set_name_s  #142 (line in Coconut source)
                if (defines)(origin, "__parseUrlPiece__"):  #142 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseUrlPiece__"))(s, *args)  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_1 = False  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #143 (line in Coconut source)
                origin = _coconut_sentinel  #143 (line in Coconut source)
                args = _coconut_sentinel  #143 (line in Coconut source)
                s = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #143 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #143 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #143 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #143 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #143 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #143 (line in Coconut source)
                args = _coconut_match_set_name_args  #143 (line in Coconut source)
                s = _coconut_match_set_name_s  #143 (line in Coconut source)
                if (defines)(origin, "__parseQueryParam__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseQueryParam__"))(s, *args)  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_1 = False  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #144 (line in Coconut source)
                origin = _coconut_sentinel  #144 (line in Coconut source)
                s = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #144 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #144 (line in Coconut source)
                s = _coconut_match_set_name_s  #144 (line in Coconut source)
                if origin in (str, T.Any, object):  #144 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_1 = False  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #145 (line in Coconut source)
                s = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #145 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #145 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_29  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                s = _coconut_match_set_name_s  #145 (line in Coconut source)

                if s == "_":  #145 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(())  #145 (line in Coconut source)
                return _coconut_tail_call_of(defaultParseError)(s)  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #146 (line in Coconut source)
                s = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #146 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #146 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_30  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                s = _coconut_match_set_name_s  #146 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode())  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #147 (line in Coconut source)
                s = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #147 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #147 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_31  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                s = _coconut_match_set_name_s  #147 (line in Coconut source)

                return _coconut_tail_call_of(parseBoundedEnumOfI)(bool, toUrlPiece, s)  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #148 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #148 (line in Coconut source)
                s = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                if _coconut_match_args[0] == int:  #148 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #148 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_32  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                s = _coconut_match_set_name_s  #148 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(signed(decimal), s)  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #149 (line in Coconut source)
                s = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #149 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #149 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_33  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_1 = True  #149 (line in Coconut source)
            if _coconut_match_check_1:  #149 (line in Coconut source)
                s = _coconut_match_set_name_s  #149 (line in Coconut source)

                return _coconut_tail_call_of((bind))(runReader(signed(decimal), s), (lambda n: (  #149 (line in Coconut source)
                    Left("underflow: {_coconut_format_0} (should be a non-negative integer)".format(_coconut_format_0=(s))) if n < 0 else Right(Natural(n)))))  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #152 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #152 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #152 (line in Coconut source)
                origin = _coconut_sentinel  #152 (line in Coconut source)
                s = _coconut_sentinel  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #152 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_34  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #152 (line in Coconut source)
                s = _coconut_match_set_name_s  #152 (line in Coconut source)
                if (_is_subclass)(origin, FixedInt):  #152 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bounded)(origin, s)  #152 (line in Coconut source)
                else:  #152 (line in Coconut source)
                    _coconut_match_check_1 = False  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #153 (line in Coconut source)
                s = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                if _coconut_match_args[0] == float:  #153 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #153 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_35  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                s = _coconut_match_set_name_s  #153 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(rational, s)  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #154 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #154 (line in Coconut source)
                origin = _coconut_sentinel  #154 (line in Coconut source)
                s = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #154 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_36  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #154 (line in Coconut source)
                s = _coconut_match_set_name_s  #154 (line in Coconut source)
                if (_is_subclass)(origin, Fixed):  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_exactly)(origin, s)  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_1 = False  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #155 (line in Coconut source)
                s = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                if _coconut_match_args[0] == NominalDiffTime:  #155 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #155 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_37  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                s = _coconut_match_set_name_s  #155 (line in Coconut source)

                return _coconut_tail_call_of(_exactly)(secondsToNominalDiffTime, s)  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #156 (line in Coconut source)
                s = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                if _coconut_match_args[0] == Version:  #156 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #156 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_38  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                s = _coconut_match_set_name_s  #156 (line in Coconut source)

                return next(  #156 (line in Coconut source)
                    (Right(v) for v, rest in readP_to_S(parseVersion, s) if not rest), defaultParseError(s))  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #159 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #159 (line in Coconut source)
                s = _coconut_sentinel  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                if _coconut_match_args[0] == UUID:  #159 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #159 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_39  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_match_check_1:  #159 (line in Coconut source)
                s = _coconut_match_set_name_s  #159 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Left("invalid UUID"), Right, _uuid_from_text(s))  #159 (line in Coconut source)

        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #160 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #160 (line in Coconut source)
                s = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                if _coconut_match_args[0] == Month:  #160 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                s = _coconut_match_set_name_s  #160 (line in Coconut source)

                return _coconut_tail_call_of(_parse_month)(s)  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #161 (line in Coconut source)
                s = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                if _coconut_match_args[0] == Quarter:  #161 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_41  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                s = _coconut_match_set_name_s  #161 (line in Coconut source)

                return _coconut_tail_call_of(_parse_quarter)(s)  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #162 (line in Coconut source)
                origin = _coconut_sentinel  #162 (line in Coconut source)
                s = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #162 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_42  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #162 (line in Coconut source)
                s = _coconut_match_set_name_s  #162 (line in Coconut source)
                if origin in _iso_formats:  #162 (line in Coconut source)

                    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, asTypeOf(iso8601ParseM(origin, s), nothing))  #163 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_1 = False  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #164 (line in Coconut source)
                origin = _coconut_sentinel  #164 (line in Coconut source)
                args = _coconut_sentinel  #164 (line in Coconut source)
                s = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #164 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #164 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_43  #164 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_44  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_45  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #164 (line in Coconut source)
                args = _coconut_match_set_name_args  #164 (line in Coconut source)
                s = _coconut_match_set_name_s  #164 (line in Coconut source)
                if origin is Maybe or origin is Just:  #164 (line in Coconut source)

                    if s[:7].lower() == "nothing":  #165 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(nothing)  #165 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(Just, parseUrlPieceWithPrefix(_arg(args), "Just ", s))  #165 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #166 (line in Coconut source)
                args = _coconut_sentinel  #166 (line in Coconut source)
                s = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #166 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #166 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #166 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #166 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_47  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                args = _coconut_match_set_name_args  #166 (line in Coconut source)
                s = _coconut_match_set_name_s  #166 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([parseUrlPiece(tp, s) for tp in args if tp is not type(None)])  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #167 (line in Coconut source)
                args = _coconut_sentinel  #167 (line in Coconut source)
                s = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #167 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #167 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #167 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_48  #167 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_49  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                args = _coconut_match_set_name_args  #167 (line in Coconut source)
                s = _coconut_match_set_name_s  #167 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(  #167 (line in Coconut source)
                    [fmap(Right, parseUrlPieceWithPrefix(_arg(args[1:]), "Right ", s)),  #168 (line in Coconut source)
                    fmap(Left, parseUrlPieceWithPrefix(_arg(args), "Left ", s))])  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                origin = _coconut_sentinel  #171 (line in Coconut source)
                args = _coconut_sentinel  #171 (line in Coconut source)
                s = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #171 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #171 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_52  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #171 (line in Coconut source)
                args = _coconut_match_set_name_args  #171 (line in Coconut source)
                s = _coconut_match_set_name_s  #171 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #171 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, parseUrlPiece(_arg(tuple(field_types(origin, args).values())), s))  #172 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_1 = False  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #173 (line in Coconut source)
                origin = _coconut_sentinel  #173 (line in Coconut source)
                s = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #173 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_53  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #173 (line in Coconut source)
                s = _coconut_match_set_name_s  #173 (line in Coconut source)
                if _is_enumeration(origin):  #173 (line in Coconut source)

                    return next(  #174 (line in Coconut source)
                        (Right(x) for x in (variant() for variant in _variants(origin)) if toUrlPiece(x).lower() == s.lower()),  #175 (line in Coconut source)
                        defaultParseError(s))  #176 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_1 = False  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #178 (line in Coconut source)
                origin = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #178 (line in Coconut source)

                raise TypeError("no FromHttpApiData instance for {_coconut_format_0}".format(_coconut_format_0=(getattr(origin, '__name__', origin))))  #179 (line in Coconut source)



        if _coconut_match_check_1 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse:', _coconut_match_args)  #140 (line in Coconut source)




def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #182 (line in Coconut source)
    return args[0] if args else T.Any  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #182 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #185 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #185 (line in Coconut source)


def _first_that_fits(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #188 (line in Coconut source)
    return next((r for r in results if (isinstance)(r, Right)), results[-1])  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #188 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def runReader(reader: Reader, s: str) -> Either[str, T.Any]:  #192 (line in Coconut source)
    """
    runReader :: Reader a -> Text -> Either Text a
    -- with a reader from Data.Text.Read, which has to read all of it
    """  #196 (line in Coconut source)
    _coconut_case_match_to_0 = reader(s)  #197 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #198 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #198 (line in Coconut source)
        err = _coconut_sentinel  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #198 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  #198 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_54[0]  #198 (line in Coconut source)
            _coconut_case_match_check_0 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_0:  #198 (line in Coconut source)
        err = _coconut_match_set_name_err  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #198 (line in Coconut source)
        return _coconut_tail_call_of(Left)("could not parse: `{_coconut_format_0}' ({_coconut_format_1})".format(_coconut_format_0=(s), _coconut_format_1=(err)))  #198 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #199 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
            x = _coconut_sentinel  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #199 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  #199 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #199 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_temp_55[0]  #199 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 2) and (_coconut_match_temp_56[1] == ""):  #199 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56[0]  #199 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_0:  #199 (line in Coconut source)
            x = _coconut_match_set_name_x  #199 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #199 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, "")) = Right(x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #199 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #199 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #192 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _exactly(convert: _coconut.typing.Callable[[_Fraction], T.Any], s: str) -> Either[str, T.Any]:  #203 (line in Coconut source)
    """A number that a float isn't exact enough for."""  #204 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda _: convert(_Fraction(s)), runReader(rational, s))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #203 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _parse_bounded(tp: T.Any, s: str) -> Either[str, T.Any]:  #208 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(minBound(tp)), int(maxBound(tp))  #213 (line in Coconut source)


    return _coconut_tail_call_of((bind))(runReader(signed(decimal) if _coconut_where_low_0 < 0 else decimal, s), (lambda n: (  #209 (line in Coconut source)
        Right(tp(n)) if _coconut_where_low_0 <= n <=  #210 (line in Coconut source)
        _coconut_where_high_0 else Left("out of bounds: `{_coconut_format_0}' (should be between {_coconut_format_1} and {_coconut_format_2})".format(_coconut_format_0=(s), _coconut_format_1=(_coconut_where_low_0), _coconut_format_2=(_coconut_where_high_0))))))  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_bounded)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _parse_month(s: str) -> Either[str, Month]:  #216 (line in Coconut source)
    _coconut_where_m_0 = _re.fullmatch("(-?[0-9]{4,})-([0-9]{2})", s, _re.ASCII)  #218 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, fromYearMonthValid(int(_coconut_where_m_0[1]), int(_coconut_where_m_0[2])) if _coconut_where_m_0 else nothing)  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_month)  #216 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _parse_quarter(s: str) -> Either[str, Quarter]:  #221 (line in Coconut source)
    _coconut_where_m_1 = _re.fullmatch("(-?[0-9]{4,})-[qQ]([1-4])", s, _re.ASCII)  #223 (line in Coconut source)


    if _coconut_where_m_1:  #222 (line in Coconut source)
        return _coconut_tail_call_of(Right)(fromYearQuarter(int(_coconut_where_m_1[1]), _quarters[int(_coconut_where_m_1[2]) - 1]))  #222 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_quarter)  #221 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def parseQueryParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #226 (line in Coconut source)
    """
    parseQueryParam :: FromHttpApiData a => Text -> Either Text a
    """  #229 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #231 (line in Coconut source)


    if (defines)(_coconut_where_origin_1, "__parseQueryParam__"):  #230 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_1, "__parseQueryParam__"))(s, *_coconut_where_args_1)  #230 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(_coconut_where_origin_1, _coconut_where_args_1, s)  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParam)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def parseHeader(tp: T.Any, s: bytes) -> Either[str, T.Any]:  #234 (line in Coconut source)
    """
    parseHeader :: FromHttpApiData a => ByteString -> Either Text a
    """  #237 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #241 (line in Coconut source)


    if (defines)(_coconut_where_origin_2, "__parseHeader__"):  #238 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_2, "__parseHeader__"))(s, *_coconut_where_args_2)  #238 (line in Coconut source)
    if _coconut_where_origin_2 is bytes:  #239 (line in Coconut source)
        return _coconut_tail_call_of(Right)(s)  #239 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_decoded(s), (lambda text: _parse(_coconut_where_origin_2, _coconut_where_args_2, text)))  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeader)  #234 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _decoded(s: bytes) -> Either[str, str]:  #244 (line in Coconut source)
    """The text that s is in UTF-8."""  #245 (line in Coconut source)
    decoded = safe_call(s.decode)  #246 (line in Coconut source)
    if decoded.result is None:  #247 (line in Coconut source)
        return _coconut_tail_call_of(Left)("could not decode {_coconut_format_0}".format(_coconut_format_0=(show(s))))  #247 (line in Coconut source)
    return _coconut_tail_call_of(Right)(decoded.result)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #244 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def parseUrlPieces(tp: T.Any, xs: T.Any) -> Either[str, T.Any]:  #250 (line in Coconut source)
    """
    parseUrlPieces :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseUrlPiece, tp), xs), Right(()))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieces)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def parseQueryParams(tp: T.Any, xs: T.Any) -> Either[str, T.Any]:  #257 (line in Coconut source)
    """
    parseQueryParams :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseQueryParam, tp), xs), Right(()))  #261 (line in Coconut source)


# Maybe parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParams)  #257 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def parseUrlPieceMaybe(tp: T.Any, s: str) -> Maybe[T.Any]:  #267 (line in Coconut source)
    """
    parseUrlPieceMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseUrlPiece(tp, s))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceMaybe)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def parseHeaderMaybe(tp: T.Any, s: bytes) -> Maybe[T.Any]:  #274 (line in Coconut source)
    """
    parseHeaderMaybe :: FromHttpApiData a => ByteString -> Maybe a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseHeader(tp, s))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderMaybe)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def parseQueryParamMaybe(tp: T.Any, s: str) -> Maybe[T.Any]:  #281 (line in Coconut source)
    """
    parseQueryParamMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseQueryParam(tp, s))  #285 (line in Coconut source)


# Prefix parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamMaybe)  #281 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def parseUrlPieceWithPrefix(tp: T.Any, prefix: str, s: str) -> Either[str, T.Any]:  #291 (line in Coconut source)
    """
    parseUrlPieceWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    -- whatever case the prefix is in
    """  #295 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #296 (line in Coconut source)
        return _coconut_tail_call_of(parseUrlPiece)(tp, s[len(prefix):])  #296 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceWithPrefix)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def parseHeaderWithPrefix(tp: T.Any, prefix: bytes, s: bytes) -> Either[str, T.Any]:  #299 (line in Coconut source)
    """
    parseHeaderWithPrefix :: FromHttpApiData a => ByteString -> ByteString -> Either Text a
    """  #302 (line in Coconut source)
    if s.startswith(prefix):  #303 (line in Coconut source)
        return _coconut_tail_call_of(parseHeader)(tp, s[len(prefix):])  #303 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(show(s))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderWithPrefix)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def parseQueryParamWithPrefix(tp: T.Any, prefix: str, s: str) -> Either[str, T.Any]:  #306 (line in Coconut source)
    """
    parseQueryParamWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    """  #309 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #310 (line in Coconut source)
        return _coconut_tail_call_of(parseQueryParam)(tp, s[len(prefix):])  #310 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #310 (line in Coconut source)


# Bounded enumerations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamWithPrefix)  #306 (line in Coconut source)


def parseBoundedEnumOf(tp: T.Any, shown: _coconut.typing.Callable[[T.Any], str], s: str) -> Either[str, T.Any]:  #316 (line in Coconut source)
    """
    parseBoundedEnumOf :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- whichever of tp's values is shown as s
    """  #320 (line in Coconut source)
    return next((Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if shown(x) == s), defaultParseError(s))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOf)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def parseBoundedEnumOfI(tp: T.Any, shown: _coconut.typing.Callable[[T.Any], str], s: str) -> Either[str, T.Any]:  #324 (line in Coconut source)
    """
    parseBoundedEnumOfI :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- in any case
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(defaultParseError(s)), Right, parseBoundedEnumOf(tp, _coconut_base_compose(shown, (((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), 0, False)), s.lower()))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOfI)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def parseBoundedTextData(tp: T.Any, s: str) -> Either[str, T.Any]:  #332 (line in Coconut source)
    """
    parseBoundedTextData :: (Show a, Bounded a, Enum a) => Text -> Either Text a
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, showTextData, s)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedTextData)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def parseBoundedUrlPiece(tp: T.Any, s: str) -> Either[str, T.Any]:  #339 (line in Coconut source)
    """
    parseBoundedUrlPiece :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toUrlPiece, s)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedUrlPiece)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def parseBoundedQueryParam(tp: T.Any, s: str) -> Either[str, T.Any]:  #346 (line in Coconut source)
    """
    parseBoundedQueryParam :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toQueryParam, s)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedQueryParam)  #346 (line in Coconut source)


def parseBoundedHeader(tp: T.Any, s: bytes) -> Either[str, T.Any]:  #353 (line in Coconut source)
    """
    parseBoundedHeader :: (ToHttpApiData a, Bounded a, Enum a) => ByteString -> Either Text a
    """  #356 (line in Coconut source)
    return next((Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if toHeader(x) == s), defaultParseError(show(s)))  #357 (line in Coconut source)


# Helpers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedHeader)  #353 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def defaultParseError(s: str) -> Either[str, T.Any]:  #363 (line in Coconut source)
    """
    defaultParseError :: Text -> Either Text a
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(Left)("could not parse: `{_coconut_format_0}'".format(_coconut_format_0=(s)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParseError)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def parseMaybeTextData(parse: _coconut.typing.Callable[[str], Maybe[T.Any]], s: str) -> Either[str, T.Any]:  #370 (line in Coconut source)
    """
    parseMaybeTextData :: (Text -> Maybe a) -> Text -> Either Text a
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, parse(s))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybeTextData)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def showTextData(x: T.Any) -> str:  #377 (line in Coconut source)
    """
    showTextData :: Show a => a -> Text
    -- in lower case
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(show(x).lower)()  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTextData)  #377 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def readTextData(tp: T.Any, s: str) -> Either[str, T.Any]:  #385 (line in Coconut source)
    """
    readTextData :: Read a => Text -> Either Text a
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(parseMaybeTextData)(_coconut_complex_partial(readMaybe, {1: tp}, 2, ()), s)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTextData)  #385 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #392 (line in Coconut source)
if TYPE_CHECKING:  #392 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.typing.Tuple['Either[str, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __match_args__ = ('getLenientData',)  #392 (line in Coconut source)
        def __new__(cls, getLenientData: 'Either[str, _coconut_typevar_A_0]'):  #392 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #392 (line in Coconut source)
        @_coconut.property  #392 (line in Coconut source)
        def getLenientData(self) -> 'Either[str, _coconut_typevar_A_0]':  #392 (line in Coconut source)
            raise _coconut.NotImplementedError()  #392 (line in Coconut source)
else:  #392 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.typing.NamedTuple("LenientData", [("getLenientData", 'Either[str, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
        __slots__ = ()  #392 (line in Coconut source)
class LenientData(_coconut_data_fields_LenientData[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #392 (line in Coconut source)
    """
    newtype LenientData a = LenientData {getLenientData :: Either Text a}
    -- one that's there, but might not have been possible to parse
    """  #396 (line in Coconut source)

    __slots__ = ()  #392 (line in Coconut source)
    _coconut_is_data = True  #392 (line in Coconut source)
    __match_args__ = ('getLenientData',)  #392 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #392 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #392 (line in Coconut source)
    def __eq__(self, other):  #392 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #392 (line in Coconut source)
    def __hash__(self):  #392 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #392 (line in Coconut source)
    if not TYPE_CHECKING:  #392 (line in Coconut source)
        getLenientData: Either[str, _coconut_typevar_A_0]  #392 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #392 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #392 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #392 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #392 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #392 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLenientData,) = _coconut.data_field_getters(1)  #392 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #392 (line in Coconut source)

    @staticmethod  #398 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def __parseUrlPiece__(s: str, *args: T.Any) -> Either[str, T.Any]:  #399 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #399 (line in Coconut source)
            LenientData(parseUrlPiece(_arg(args), s)))  #400 (line in Coconut source)


    @staticmethod  #403 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def __parseQueryParam__(s: str, *args: T.Any) -> Either[str, T.Any]:  #404 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #404 (line in Coconut source)
            LenientData(parseQueryParam(_arg(args), s)))  #405 (line in Coconut source)


    @staticmethod  #408 (line in Coconut source)
    @_coconut_tco  #409 (line in Coconut source)
    def __parseHeader__(s: bytes, *args: T.Any) -> Either[str, T.Any]:  #409 (line in Coconut source)
        return _coconut_tail_call_of(Right)(LenientData(parseHeader(_arg(args), s)))  #409 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLenientData',))  #409 (line in Coconut source)

__all__ = [  #412 (line in Coconut source)
    "Color",  #413 (line in Coconut source)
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
