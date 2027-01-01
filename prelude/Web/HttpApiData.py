#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x924e897e

# Compiled with Coconut version 3.4.0-post_dev140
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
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
from prelude.Data.ByteString.Builder import Builder  #38 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #39 (line in Coconut source)
from prelude.Data.Fixed import Pico  #39 (line in Coconut source)
from prelude.Data.Int import FixedInt  #40 (line in Coconut source)
from prelude.Data.Text.Read import Reader  #41 (line in Coconut source)
from prelude.Data.Text.Read import decimal  #41 (line in Coconut source)
from prelude.Data.Text.Read import rational  #41 (line in Coconut source)
from prelude.Data.Text.Read import signed  #41 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #42 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import fromYearMonthValid  #42 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Quarter  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import _quarters  #43 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import fromYearQuarter  #43 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #44 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #44 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #44 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import _iso_formats  #49 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #49 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #49 (line in Coconut source)
from prelude.Data.UUID import UUID  #50 (line in Coconut source)
from prelude.Data.UUID import fromText as _uuid_from_text  #50 (line in Coconut source)
from prelude.Data.UUID import toText as _uuid_to_text  #50 (line in Coconut source)
from prelude.Data.Version import Version  #51 (line in Coconut source)
from prelude.Data.Version import parseVersion  #51 (line in Coconut source)
from prelude.Data.Version import showVersion  #51 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncodeBuilder  #52 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #53 (line in Coconut source)
from prelude.Text.Read import readMaybe  #54 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #55 (line in Coconut source)
from prelude.typevars import TypeForm  #56 (line in Coconut source)
from prelude.util import _union_variants  #57 (line in Coconut source)
from prelude.util import field_types  #57 (line in Coconut source)
from prelude.util import type_parts  #57 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #58 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #58 (line in Coconut source)
from prelude.Web.Cookie import renderSetCookieBS  #58 (line in Coconut source)


# class ToHttpApiData:


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def toUrlPiece(x: T.Any) -> str:  #64 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #64 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_x_0 = x  #69 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toUrlPiece__"):  #69 (line in Coconut source)
            return method(_coconut_case_x_0, "__toUrlPiece__")()  #69 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #70 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toQueryParam__"):  #70 (line in Coconut source)
            return method(_coconut_case_x_1, "__toQueryParam__")()  #70 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #71 (line in Coconut source)
        if type(_coconut_case_x_2) is tuple and not _coconut_case_x_2:  #71 (line in Coconut source)
            return "_"  #71 (line in Coconut source)
        if _coconut.isinstance(x, str):  #72 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #72 (line in Coconut source)
            return str(_coconut_case_x_3)  #72 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #73 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #73 (line in Coconut source)
            return str(_coconut_case_x_4).lower()  #73 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #74 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #74 (line in Coconut source)
            return _coconut_case_x_5.decode()  #74 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #75 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #75 (line in Coconut source)
            return "just " + toUrlPiece(_coconut_case_x_6)  #75 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #76 (line in Coconut source)
            return "nothing"  #76 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #77 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #77 (line in Coconut source)
            return "left " + toUrlPiece(_coconut_case_x_7)  #77 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #78 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #78 (line in Coconut source)
            return "right " + toUrlPiece(_coconut_case_x_8)  #78 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(SetCookie, _coconut.typing.cast(SetCookie, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #79 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #79 (line in Coconut source)
            return toHeader(_coconut_case_x_9).decode("utf-8", "replace")  #79 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Version, _coconut.typing.cast(Version, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #80 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #80 (line in Coconut source)
            return showVersion(_coconut_case_x_10)  #80 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(UUID, _coconut.typing.cast(UUID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #81 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #81 (line in Coconut source)
            return _uuid_to_text(_coconut_case_x_11)  #81 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(NominalDiffTime, _coconut.typing.cast(NominalDiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #82 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #82 (line in Coconut source)
            return show(Pico(nominalDiffTimeToSeconds(_coconut_case_x_12)))  #82 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #83 (line in Coconut source)
        if type(_coconut_case_x_13) in _iso_formats:  #83 (line in Coconut source)
            return iso8601Show(_coconut_case_x_13)  #83 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #84 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #84 (line in Coconut source)
            return toUrlPiece(_coconut_case_x_14.unwrap())  #84 (line in Coconut source)
        _coconut_case_x_15 = _coconut_sentinel  #85 (line in Coconut source)
        if (isinstance)(_coconut_case_x_15, (int, float, Fixed, Month, Quarter)) or _is_enumeration(type(_coconut_case_x_15)):  #87 (line in Coconut source)
            return showTextData(_coconut_case_x_15)  #88 (line in Coconut source)
        _coconut_case_x_16 = _coconut_sentinel  #89 (line in Coconut source)
        raise TypeError(f"no ToHttpApiData instance for {type(_coconut_case_x_16).__name__}")  #90 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #64 (line in Coconut source)
    def toUrlPiece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    toUrlPiece :: ToHttpApiData a => a -> Text
    """  #64 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #64 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #64 (line in Coconut source)
        while True:  #64 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)
                    if (defines)(x, "__toUrlPiece__"):  #69 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toUrlPiece__"))()  #69 (line in Coconut source)
                    else:  #69 (line in Coconut source)
                        _coconut_match_check_0 = False  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #70 (line in Coconut source)
                    if not _coconut_match_kwargs:  #70 (line in Coconut source)
                        _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if (defines)(x, "__toQueryParam__"):  #70 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        _coconut_match_check_0 = False  #70 (line in Coconut source)

            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)
                    if type(x) is tuple and not x:  #71 (line in Coconut source)

                        return "_"  #71 (line in Coconut source)
                    else:  #71 (line in Coconut source)
                        _coconut_match_check_0 = False  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, str):  #72 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)

                    return str(x)  #72 (line in Coconut source)

            if not _coconut_match_check_0:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_4, bool):  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

                    return _coconut_tail_call_of(str(x).lower)()  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #74 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, bytes):  #74 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)()  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #75 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #75 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #75 (line in Coconut source)
                            if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                _coconut_match_check_0 = True  #75 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #75 (line in Coconut source)
                            _coconut_match_check_0 = None  #75 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)

                    return "just " + toUrlPiece(x)  #75 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #76 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #76 (line in Coconut source)
                            _coconut_match_check_0 = None  #76 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)

                    return "nothing"  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #77 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #77 (line in Coconut source)
                            _coconut_match_check_0 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

                    return "left " + toUrlPiece(x)  #77 (line in Coconut source)

            if not _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #78 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #78 (line in Coconut source)
                            _coconut_match_check_0 = None  #78 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)

                    return "right " + toUrlPiece(x)  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, SetCookie):  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    return _coconut_tail_call_of(toHeader(x).decode)("utf-8", "replace")  #79 (line in Coconut source)

            if not _coconut_match_check_0:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Version):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)

                    return _coconut_tail_call_of(showVersion)(x)  #80 (line in Coconut source)

            if not _coconut_match_check_0:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, UUID):  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)

                    return _coconut_tail_call_of(_uuid_to_text)(x)  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, NominalDiffTime):  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    x = _coconut_match_set_name_x  #82 (line in Coconut source)

                    return _coconut_tail_call_of(show)(Pico(nominalDiffTimeToSeconds(x)))  #82 (line in Coconut source)

            if not _coconut_match_check_0:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)
                    if type(x) in _iso_formats:  #83 (line in Coconut source)

                        return _coconut_tail_call_of(iso8601Show)(x)  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut_match_check_0 = False  #83 (line in Coconut source)

            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Wrapper):  #84 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)

                    try:  #84 (line in Coconut source)
                        _coconut_tre_check_0 = toUrlPiece is _coconut_recursive_func_0  #84 (line in Coconut source)
                    except _coconut.NameError:  #84 (line in Coconut source)
                        _coconut_tre_check_0 = False  #84 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #84 (line in Coconut source)
                        continue  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        return _coconut_tail_call_of(toUrlPiece)(x.unwrap())  #84 (line in Coconut source)


            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  #85 (line in Coconut source)
                    if (isinstance)(x, (int, float, Fixed, Month, Quarter)) or _is_enumeration(type(x)):  #87 (line in Coconut source)

                        return _coconut_tail_call_of(showTextData)(x)  #88 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    x = _coconut_match_set_name_x  #89 (line in Coconut source)

                    raise TypeError(f"no ToHttpApiData instance for {type(x).__name__}")  #90 (line in Coconut source)



            if not _coconut_match_check_0:  #64 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toUrlPiece', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)
            return None  #64 (line in Coconut source)

    _coconut_recursive_func_0 = toUrlPiece  #64 (line in Coconut source)



def _is_enumeration(cls: T.Any) -> bool:  #93 (line in Coconut source)
    """Whether it's a type like union Color: ..., or one of its constructors, none of which have fields."""  #94 (line in Coconut source)
    return bool(variants := _variants(cls)) and all((not variant._fields for variant in variants))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #93 (line in Coconut source)


def _variants(cls: T.Any) -> T.List[T.Any]:  #98 (line in Coconut source)
    return list(_union_variants(cls)) or ([cls,] if (hasattr)(cls, "_fields") else [])  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def toQueryParam(x: T.Any) -> str:  #102 (line in Coconut source)
    """
    toQueryParam :: ToHttpApiData a => a -> Text
    """  #105 (line in Coconut source)
    if (defines)(x, "__toQueryParam__"):  #106 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toQueryParam__"))()  #106 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece)(x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParam)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def toHeader(x: T.Any) -> bytes:  #109 (line in Coconut source)
    """
    toHeader :: ToHttpApiData a => a -> ByteString
    """  #112 (line in Coconut source)
    if (defines)(x, "__toHeader__"):  #113 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__toHeader__"))()  #113 (line in Coconut source)
    if (isinstance)(x, SetCookie):  #115 (line in Coconut source)
        return _coconut_tail_call_of(renderSetCookieBS)(x)  #114 (line in Coconut source)
    if (_coconut.isinstance)(x, bytes):  #117 (line in Coconut source)
        return x  #117 (line in Coconut source)
    return _coconut_tail_call_of(toUrlPiece(x).encode)()  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHeader)  #109 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def toEncodedUrlPiece(x: T.Any) -> Builder:  #122 (line in Coconut source)
    """
    toEncodedUrlPiece :: ToHttpApiData a => a -> Builder
    -- with whatever can't be in a URL escaped
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(False, toUrlPiece(x).encode())  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedUrlPiece)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def toEncodedQueryParam(x: T.Any) -> Builder:  #130 (line in Coconut source)
    """
    toEncodedQueryParam :: ToHttpApiData a => a -> Builder
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeBuilder)(True, toQueryParam(x).encode())  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEncodedQueryParam)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def toUrlPieces(xs: T.Any) -> T.Any:  #137 (line in Coconut source)
    """
    toUrlPieces :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toUrlPiece, xs)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUrlPieces)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def toQueryParams(xs: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    toQueryParams :: (Functor t, ToHttpApiData a) => t a -> t Text
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(toQueryParam, xs)  #148 (line in Coconut source)


# class FromHttpApiData:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toQueryParams)  #144 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def parseUrlPiece(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Either[str, _coconut_typevar_A_0]:  #154 (line in Coconut source)
    """
    parseUrlPiece :: FromHttpApiData a => Text -> Either Text a
    """  #157 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #159 (line in Coconut source)


    return _coconut_tail_call_of(_parse)(_coconut_where_origin_0, _coconut_where_args_0, s)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPiece)  #154 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _parse(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #162 (line in Coconut source)

        _coconut_case_origin_0 = origin  #164 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__parseUrlPiece__"):  #168 (line in Coconut source)
            return method(_coconut_case_origin_0, "__parseUrlPiece__")(s, *args)  #169 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #170 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseQueryParam__"):  #174 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseQueryParam__")(s, *args)  #175 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #176 (line in Coconut source)
        if _coconut_case_origin_2 in (str, T.Any, object):  #176 (line in Coconut source)
            return Right(s)  #176 (line in Coconut source)
        _coconut_case_item_0 = origin  #177 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            return Right(()) if s == "_" else defaultParseError(s)  #177 (line in Coconut source)
        _coconut_case_item_1 = origin  #178 (line in Coconut source)
        if _coconut.bool():  #178 (line in Coconut source)
            return Right(s.encode())  #178 (line in Coconut source)
        _coconut_case_item_2 = origin  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            return parseBoundedEnumOfI(bool, toUrlPiece, s)  #179 (line in Coconut source)
        _coconut_case_item_3 = origin  #180 (line in Coconut source)
        if _coconut.bool():  #180 (line in Coconut source)
            return runReader(signed(decimal), s)  #180 (line in Coconut source)
        _coconut_case_item_4 = origin  #181 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            return (bind)(runReader(signed(decimal), s), (lambda n: (  #181 (line in Coconut source)
                Left(f"underflow: {s} (should be a non-negative integer)")  #182 (line in Coconut source)
                if n < 0  #183 (line in Coconut source)
                else Right(Natural(n)))))  #184 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #186 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_3, FixedInt):  #186 (line in Coconut source)
            return _parse_bounded(_coconut_case_origin_3, s)  #186 (line in Coconut source)
        _coconut_case_item_5 = origin  #187 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            return runReader(rational, s)  #187 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #188 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_4, Fixed):  #188 (line in Coconut source)
            return _exactly(_coconut_case_origin_4, s)  #188 (line in Coconut source)
        _coconut_case_item_6 = origin  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            return _exactly(secondsToNominalDiffTime, s)  #189 (line in Coconut source)
        _coconut_case_item_7 = origin  #190 (line in Coconut source)
        if _coconut.bool():  #190 (line in Coconut source)
            return next(  #190 (line in Coconut source)
                (Right(v) for v, rest in readP_to_S(parseVersion, s) if not rest),  #191 (line in Coconut source)
                defaultParseError(s))  #192 (line in Coconut source)
        _coconut_case_item_8 = origin  #194 (line in Coconut source)
        if _coconut.bool():  #194 (line in Coconut source)
            return maybe(Left("invalid UUID"), Right, _uuid_from_text(s))  #194 (line in Coconut source)
        _coconut_case_item_9 = origin  #195 (line in Coconut source)
        if _coconut.bool():  #195 (line in Coconut source)
            return _parse_month(s)  #195 (line in Coconut source)
        _coconut_case_item_10 = origin  #196 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            return _parse_quarter(s)  #196 (line in Coconut source)
        _coconut_case_item_11 = origin  #197 (line in Coconut source)
        if _coconut.bool():  #197 (line in Coconut source)
            return Right(parseSetCookie(s.encode()))  #197 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #198 (line in Coconut source)
        if _coconut_case_origin_5 in _iso_formats:  #198 (line in Coconut source)
            return maybe(defaultParseError(s), Right, asTypeOf(iso8601ParseM(_coconut_case_origin_5, s), nothing))  #199 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #200 (line in Coconut source)
        if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #200 (line in Coconut source)
            return (Right(nothing)  #201 (line in Coconut source)
                if s[:7].lower() == "nothing"  #202 (line in Coconut source)
                else fmap(Just, parseUrlPieceWithPrefix(_arg(args), "Just ", s)))  #203 (line in Coconut source)
        if _coconut.bool():  #205 (line in Coconut source)
            return _first_that_fits(  #205 (line in Coconut source)
                [parseUrlPiece(tp, s) for tp in args if tp is not type(None)])  #206 (line in Coconut source)
        _coconut_case_item_12 = origin  #208 (line in Coconut source)
        if _coconut.bool():  #208 (line in Coconut source)
            return _first_that_fits([  #208 (line in Coconut source)
                fmap(Right, parseUrlPieceWithPrefix(_arg(args[1:]), "Right ", s)),  #209 (line in Coconut source)
                fmap(Left, parseUrlPieceWithPrefix(_arg(args), "Left ", s))])  #210 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #212 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_7, Wrapper):  #212 (line in Coconut source)
            return fmap(_coconut_case_origin_7, parseUrlPiece(_arg(tuple(field_types(_coconut_case_origin_7, args).values())), s))  #213 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #214 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_8):  #214 (line in Coconut source)
            return next((  #215 (line in Coconut source)
                    Right(x)  #217 (line in Coconut source)
                    for x in (variant() for variant in _variants(_coconut_case_origin_8))  #218 (line in Coconut source)
                    if toUrlPiece(x).lower() == s.lower()),  #219 (line in Coconut source)
                defaultParseError(s))  #221 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #223 (line in Coconut source)
        raise TypeError(  #224 (line in Coconut source)
            f"no FromHttpApiData instance for {getattr(_coconut_case_origin_9, '__name__', _coconut_case_origin_9)}")  #225 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #162 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #164 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #164 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #164 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_24  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #164 (line in Coconut source)
                args = _coconut_match_set_name_args  #164 (line in Coconut source)
                s = _coconut_match_set_name_s  #164 (line in Coconut source)
                if (defines)(origin, "__parseUrlPiece__"):  #168 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseUrlPiece__"))(s, *args)  #169 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #170 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #170 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #170 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #170 (line in Coconut source)
                args = _coconut_match_set_name_args  #170 (line in Coconut source)
                s = _coconut_match_set_name_s  #170 (line in Coconut source)
                if (defines)(origin, "__parseQueryParam__"):  #174 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseQueryParam__"))(s, *args)  #175 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_1 = False  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #176 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #176 (line in Coconut source)
                s = _coconut_match_set_name_s  #176 (line in Coconut source)
                if origin in (str, T.Any, object):  #176 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_1 = False  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #177 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_29  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                s = _coconut_match_set_name_s  #177 (line in Coconut source)

                if s == "_":  #177 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(())  #177 (line in Coconut source)
                return _coconut_tail_call_of(defaultParseError)(s)  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #178 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #178 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_30  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                s = _coconut_match_set_name_s  #178 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode())  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #179 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #179 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_31  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                s = _coconut_match_set_name_s  #179 (line in Coconut source)

                return _coconut_tail_call_of(parseBoundedEnumOfI)(bool, toUrlPiece, s)  #179 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                if _coconut_match_args[0] == int:  #180 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #180 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_32  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                s = _coconut_match_set_name_s  #180 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(signed(decimal), s)  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #181 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #181 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_33  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                s = _coconut_match_set_name_s  #181 (line in Coconut source)

                return _coconut_tail_call_of((bind))(runReader(signed(decimal), s), (lambda n: (  #181 (line in Coconut source)
                    Left(f"underflow: {s} (should be a non-negative integer)")  #182 (line in Coconut source)
                    if n < 0  #183 (line in Coconut source)
                    else Right(Natural(n)))))  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #186 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_34  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #186 (line in Coconut source)
                s = _coconut_match_set_name_s  #186 (line in Coconut source)
                if (_is_subclass)(origin, FixedInt):  #186 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_bounded)(origin, s)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_1 = False  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                if _coconut_match_args[0] == float:  #187 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #187 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_35  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                s = _coconut_match_set_name_s  #187 (line in Coconut source)

                return _coconut_tail_call_of(runReader)(rational, s)  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #188 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_36  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #188 (line in Coconut source)
                s = _coconut_match_set_name_s  #188 (line in Coconut source)
                if (_is_subclass)(origin, Fixed):  #188 (line in Coconut source)

                    return _coconut_tail_call_of(_exactly)(origin, s)  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                if _coconut_match_args[0] == NominalDiffTime:  #189 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #189 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_37  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_1 = True  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)
                s = _coconut_match_set_name_s  #189 (line in Coconut source)

                return _coconut_tail_call_of(_exactly)(secondsToNominalDiffTime, s)  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                if _coconut_match_args[0] == Version:  #190 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #190 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_38  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                s = _coconut_match_set_name_s  #190 (line in Coconut source)

                return next(  #190 (line in Coconut source)
                    (Right(v) for v, rest in readP_to_S(parseVersion, s) if not rest),  #191 (line in Coconut source)
                    defaultParseError(s))  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                if _coconut_match_args[0] == UUID:  #194 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #194 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_39  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                s = _coconut_match_set_name_s  #194 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Left("invalid UUID"), Right, _uuid_from_text(s))  #194 (line in Coconut source)

        if not _coconut_match_check_1:  #195 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                if _coconut_match_args[0] == Month:  #195 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #195 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_40  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_1 = True  #195 (line in Coconut source)
            if _coconut_match_check_1:  #195 (line in Coconut source)
                s = _coconut_match_set_name_s  #195 (line in Coconut source)

                return _coconut_tail_call_of(_parse_month)(s)  #195 (line in Coconut source)

        if not _coconut_match_check_1:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                if _coconut_match_args[0] == Quarter:  #196 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #196 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_41  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                s = _coconut_match_set_name_s  #196 (line in Coconut source)

                return _coconut_tail_call_of(_parse_quarter)(s)  #196 (line in Coconut source)

        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                if _coconut_match_args[0] == SetCookie:  #197 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #197 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_42  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                s = _coconut_match_set_name_s  #197 (line in Coconut source)

                return _coconut_tail_call_of(Right)(parseSetCookie(s.encode()))  #197 (line in Coconut source)

        if not _coconut_match_check_1:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #198 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_43  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_1 = True  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #198 (line in Coconut source)
                s = _coconut_match_set_name_s  #198 (line in Coconut source)
                if origin in _iso_formats:  #198 (line in Coconut source)

                    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, asTypeOf(iso8601ParseM(origin, s), nothing))  #199 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_1 = False  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #200 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #200 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #200 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_44  #200 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_45  #200 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_46  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #200 (line in Coconut source)
                args = _coconut_match_set_name_args  #200 (line in Coconut source)
                s = _coconut_match_set_name_s  #200 (line in Coconut source)
                if origin is Maybe or origin is Just:  #200 (line in Coconut source)

                    if s[:7].lower() == "nothing":  #202 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(nothing)  #201 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(Just, parseUrlPieceWithPrefix(_arg(args), "Just ", s))  #203 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_1 = False  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #205 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #205 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #205 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #205 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_48  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                args = _coconut_match_set_name_args  #205 (line in Coconut source)
                s = _coconut_match_set_name_s  #205 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(  #205 (line in Coconut source)
                    [parseUrlPiece(tp, s) for tp in args if tp is not type(None)])  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #208 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #208 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #208 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_49  #208 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_50  #208 (line in Coconut source)
                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                        _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                args = _coconut_match_set_name_args  #208 (line in Coconut source)
                s = _coconut_match_set_name_s  #208 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(  #208 (line in Coconut source)
                    [fmap(Right, parseUrlPieceWithPrefix(_arg(args[1:]), "Right ", s)),  #209 (line in Coconut source)
                    fmap(Left, parseUrlPieceWithPrefix(_arg(args), "Left ", s))])  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #212 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #212 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #212 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_51  #212 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_52  #212 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_53  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #212 (line in Coconut source)
                args = _coconut_match_set_name_args  #212 (line in Coconut source)
                s = _coconut_match_set_name_s  #212 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #212 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, parseUrlPiece(_arg(tuple(field_types(origin, args).values())), s))  #213 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_1 = False  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #214 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_54  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #214 (line in Coconut source)
                s = _coconut_match_set_name_s  #214 (line in Coconut source)
                if _is_enumeration(origin):  #214 (line in Coconut source)

                    return next((  #215 (line in Coconut source)
                            Right(x)  #217 (line in Coconut source)
                            for x in (variant() for variant in _variants(origin))  #218 (line in Coconut source)
                            if toUrlPiece(x).lower() == s.lower()),  #219 (line in Coconut source)
                        defaultParseError(s))  #221 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_1 = False  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #223 (line in Coconut source)

                raise TypeError(  #224 (line in Coconut source)
                    f"no FromHttpApiData instance for {getattr(origin, '__name__', origin)}")  #225 (line in Coconut source)



        if _coconut_match_check_1 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #229 (line in Coconut source)
    return args[0] if args else T.Any  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #229 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #232 (line in Coconut source)
    return ((_coconut.isinstance)(origin, type) and (issubclass)(origin, cls))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #232 (line in Coconut source)


def _first_that_fits(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #237 (line in Coconut source)
    return next((r for r in results if (isinstance)(r, Right)), results[-1])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #237 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def runReader(reader: Reader, s: str) -> Either[str, T.Any]:  #241 (line in Coconut source)
    """
    runReader :: Reader a -> Text -> Either Text a
    -- with a reader from Data.Text.Read, which has to read all of it
    """  #245 (line in Coconut source)
    _coconut_case_match_to_0 = reader(s)  #246 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #247 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #247 (line in Coconut source)
        err = _coconut_sentinel  #247 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #247 (line in Coconut source)
        _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut_match_temp_55 is not None:  #247 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_55[0]  #247 (line in Coconut source)
            _coconut_case_match_check_0 = True  #247 (line in Coconut source)
    if _coconut_case_match_check_0:  #247 (line in Coconut source)
        err = _coconut_match_set_name_err  #247 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #247 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"could not parse: `{s}' ({err})")  #247 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #248 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
            x = _coconut_sentinel  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #248 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_56 is not None:  #248 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_temp_56[0]  #248 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 2) and (_coconut_match_temp_57[1] == ""):  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57[0]  #248 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_0:  #248 (line in Coconut source)
            x = _coconut_match_set_name_x  #248 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #248 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((x, ""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #248 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #241 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _exactly(convert: _coconut.typing.Callable[[_Fraction], T.Any], s: str) -> Either[str, T.Any]:  #252 (line in Coconut source)
    """A number that a float isn't exact enough for."""  #253 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda _: convert(_Fraction(s)), runReader(rational, s))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #252 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _parse_bounded(tp: T.Any, s: str) -> Either[str, T.Any]:  #257 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = int(minBound(tp)), int(maxBound(tp))  #262 (line in Coconut source)


    return _coconut_tail_call_of((bind))(runReader(signed(decimal) if _coconut_where_low_0 < 0 else decimal, s), (lambda n: (  #258 (line in Coconut source)
        Right(tp(n)) if _coconut_where_low_0 <= n <=  #259 (line in Coconut source)
        _coconut_where_high_0 else Left(f"out of bounds: `{s}' (should be between {_coconut_where_low_0} and {_coconut_where_high_0})"))))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_bounded)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _parse_month(s: str) -> Either[str, Month]:  #265 (line in Coconut source)
    _coconut_where_m_0 = _re.fullmatch("(-?[0-9]{4,})-([0-9]{2})", s, _re.ASCII)  #271 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #266 (line in Coconut source)
        defaultParseError(s),  #267 (line in Coconut source)
        Right,  #268 (line in Coconut source)
        fromYearMonthValid(int(_coconut_where_m_0[1]), int(_coconut_where_m_0[2])) if _coconut_where_m_0 else nothing)  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_month)  #265 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _parse_quarter(s: str) -> Either[str, Quarter]:  #274 (line in Coconut source)
    _coconut_where_m_1 = _re.fullmatch("(-?[0-9]{4,})-[qQ]([1-4])", s, _re.ASCII)  #279 (line in Coconut source)


    if _coconut_where_m_1:  #275 (line in Coconut source)
        return _coconut_tail_call_of(Right)(fromYearQuarter(int(_coconut_where_m_1[1]), _quarters[int(_coconut_where_m_1[2]) - 1]))  #275 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_quarter)  #274 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def parseQueryParam(tp: TypeForm[_coconut_typevar_A_1], s: str) -> Either[str, _coconut_typevar_A_1]:  #282 (line in Coconut source)
    """
    parseQueryParam :: FromHttpApiData a => Text -> Either Text a
    """  #285 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #291 (line in Coconut source)


    if (defines)(_coconut_where_origin_1, "__parseQueryParam__"):  #288 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_1, "__parseQueryParam__"))(s, *_coconut_where_args_1)  #287 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(_coconut_where_origin_1, _coconut_where_args_1, s)  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParam)  #282 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def parseHeader(tp: TypeForm[_coconut_typevar_A_2], s: bytes) -> Either[str, _coconut_typevar_A_2]:  #294 (line in Coconut source)
    """
    parseHeader :: FromHttpApiData a => ByteString -> Either Text a
    """  #297 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #303 (line in Coconut source)


    if (defines)(_coconut_where_origin_2, "__parseHeader__"):  #298 (line in Coconut source)
        return _coconut_tail_call_of(method(_coconut_where_origin_2, "__parseHeader__"))(s, *_coconut_where_args_2)  #298 (line in Coconut source)
    if _coconut_where_origin_2 is bytes:  #300 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, s))  #299 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_decoded(s), (lambda text: _parse(_coconut_where_origin_2, _coconut_where_args_2, text)))  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeader)  #294 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _decoded(s: bytes) -> Either[str, str]:  #306 (line in Coconut source)
    """The text that s is in UTF-8."""  #307 (line in Coconut source)
    decoded = safe_call(s.decode)  #308 (line in Coconut source)
    if decoded.result is None:  #311 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"could not decode {show(s)}")  #310 (line in Coconut source)
    return _coconut_tail_call_of(Right)(decoded.result)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #306 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def parseUrlPieces(tp: TypeForm[_coconut_typevar_A_3], xs: T.Any) -> Either[str, T.Any]:  #316 (line in Coconut source)
    """
    parseUrlPieces :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseUrlPiece, tp), xs), Right(()))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieces)  #316 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #326 (line in Coconut source)
def parseQueryParams(tp: TypeForm[_coconut_typevar_A_4], xs: T.Any) -> Either[str, T.Any]:  #323 (line in Coconut source)
    """
    parseQueryParams :: (Traversable t, FromHttpApiData a) => t Text -> Either Text (t a)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(parseQueryParam, tp), xs), Right(()))  #327 (line in Coconut source)


# Maybe parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParams)  #323 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def parseUrlPieceMaybe(tp: TypeForm[_coconut_typevar_A_5], s: str) -> Maybe[_coconut_typevar_A_5]:  #333 (line in Coconut source)
    """
    parseUrlPieceMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseUrlPiece(tp, s))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceMaybe)  #333 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def parseHeaderMaybe(tp: TypeForm[_coconut_typevar_A_6], s: bytes) -> Maybe[_coconut_typevar_A_6]:  #340 (line in Coconut source)
    """
    parseHeaderMaybe :: FromHttpApiData a => ByteString -> Maybe a
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseHeader(tp, s))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderMaybe)  #340 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def parseQueryParamMaybe(tp: TypeForm[_coconut_typevar_A_7], s: str) -> Maybe[_coconut_typevar_A_7]:  #347 (line in Coconut source)
    """
    parseQueryParamMaybe :: FromHttpApiData a => Text -> Maybe a
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(nothing), Just, parseQueryParam(tp, s))  #351 (line in Coconut source)


# Prefix parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamMaybe)  #347 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def parseUrlPieceWithPrefix(tp: TypeForm[_coconut_typevar_A_8], prefix: str, s: str) -> Either[str, _coconut_typevar_A_8]:  #357 (line in Coconut source)
    """
    parseUrlPieceWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    -- whatever case the prefix is in
    """  #361 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #364 (line in Coconut source)
        return _coconut_tail_call_of(parseUrlPiece)(tp, s[len(prefix):])  #363 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUrlPieceWithPrefix)  #357 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def parseHeaderWithPrefix(  #369 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #370 (line in Coconut source)
    prefix: bytes,  #371 (line in Coconut source)
    s: bytes  #372 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_9]:  #373 (line in Coconut source)
    """
    parseHeaderWithPrefix :: FromHttpApiData a => ByteString -> ByteString -> Either Text a
    """  #376 (line in Coconut source)
    if s.startswith(prefix):  #379 (line in Coconut source)
        return _coconut_tail_call_of(parseHeader)(tp, s[len(prefix):])  #378 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(show(s))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHeaderWithPrefix)  #369 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def parseQueryParamWithPrefix(  #384 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #385 (line in Coconut source)
    prefix: str,  #386 (line in Coconut source)
    s: str  #387 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_10]:  #388 (line in Coconut source)
    """
    parseQueryParamWithPrefix :: FromHttpApiData a => Text -> Text -> Either Text a
    """  #391 (line in Coconut source)
    if s.lower().startswith(prefix.lower()):  #394 (line in Coconut source)
        return _coconut_tail_call_of(parseQueryParam)(tp, s[len(prefix):])  #393 (line in Coconut source)
    return _coconut_tail_call_of(defaultParseError)(s)  #395 (line in Coconut source)


# Bounded enumerations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryParamWithPrefix)  #384 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #402 (line in Coconut source)

def parseBoundedEnumOf(  #402 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11],  #403 (line in Coconut source)
    shown: _coconut.typing.Callable[[T.Any], str],  #404 (line in Coconut source)
    s: str  #405 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #406 (line in Coconut source)
    """
    parseBoundedEnumOf :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- whichever of tp's values is shown as s
    """  #410 (line in Coconut source)
    return next(  #411 (line in Coconut source)
        (Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if shown(x) == s),  #412 (line in Coconut source)
        defaultParseError(s))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOf)  #402 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #417 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def parseBoundedEnumOfI(  #417 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12],  #418 (line in Coconut source)
    shown: _coconut.typing.Callable[[T.Any], str],  #419 (line in Coconut source)
    s: str  #420 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_12]:  #421 (line in Coconut source)
    """
    parseBoundedEnumOfI :: (Bounded a, Enum a) => (a -> Text) -> Text -> Either Text a
    -- in any case
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #426 (line in Coconut source)
        const(defaultParseError(s)),  #427 (line in Coconut source)
        Right,  #428 (line in Coconut source)
        parseBoundedEnumOf(tp, _coconut_base_compose(shown, (((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), 0, False)), s.lower()))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedEnumOfI)  #417 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def parseBoundedTextData(tp: TypeForm[_coconut_typevar_A_13], s: str) -> Either[str, _coconut_typevar_A_13]:  #433 (line in Coconut source)
    """
    parseBoundedTextData :: (Show a, Bounded a, Enum a) => Text -> Either Text a
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, showTextData, s)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedTextData)  #433 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def parseBoundedUrlPiece(tp: TypeForm[_coconut_typevar_A_14], s: str) -> Either[str, _coconut_typevar_A_14]:  #440 (line in Coconut source)
    """
    parseBoundedUrlPiece :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toUrlPiece, s)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedUrlPiece)  #440 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def parseBoundedQueryParam(tp: TypeForm[_coconut_typevar_A_15], s: str) -> Either[str, _coconut_typevar_A_15]:  #447 (line in Coconut source)
    """
    parseBoundedQueryParam :: (ToHttpApiData a, Bounded a, Enum a) => Text -> Either Text a
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(parseBoundedEnumOfI)(tp, toQueryParam, s)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedQueryParam)  #447 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #454 (line in Coconut source)

def parseBoundedHeader(tp: TypeForm[_coconut_typevar_A_16], s: bytes) -> Either[str, _coconut_typevar_A_16]:  #454 (line in Coconut source)
    """
    parseBoundedHeader :: (ToHttpApiData a, Bounded a, Enum a) => ByteString -> Either Text a
    """  #457 (line in Coconut source)
    return next(  #458 (line in Coconut source)
        (Right(x) for x in enumFromTo(minBound(tp), maxBound(tp)) if toHeader(x) == s),  #459 (line in Coconut source)
        defaultParseError(show(s)))  #460 (line in Coconut source)


# Helpers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBoundedHeader)  #454 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def defaultParseError(s: str) -> Either[str, T.Any]:  #467 (line in Coconut source)
    """
    defaultParseError :: Text -> Either Text a
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"could not parse: `{s}'")  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParseError)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def parseMaybeTextData(parse: _coconut.typing.Callable[[str], Maybe[T.Any]], s: str) -> Either[str, T.Any]:  #474 (line in Coconut source)
    """
    parseMaybeTextData :: (Text -> Maybe a) -> Text -> Either Text a
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(defaultParseError(s), Right, parse(s))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybeTextData)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def showTextData(x: T.Any) -> str:  #481 (line in Coconut source)
    """
    showTextData :: Show a => a -> Text
    -- in lower case
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(show(x).lower)()  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showTextData)  #481 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def readTextData(tp: TypeForm[_coconut_typevar_A_17], s: str) -> Either[str, _coconut_typevar_A_17]:  #489 (line in Coconut source)
    """
    readTextData :: Read a => Text -> Either Text a
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(parseMaybeTextData)(_coconut_complex_partial(readMaybe, {1: tp}, 2, ()), s)  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTextData)  #489 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #496 (line in Coconut source)
if TYPE_CHECKING:  #496 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.typing.Tuple['Either[str, _coconut_typevar_A_18]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_18]):  #496 (line in Coconut source)
        __match_args__ = ('getLenientData',)  #496 (line in Coconut source)
        def __new__(cls, getLenientData: 'Either[str, _coconut_typevar_A_18]'):  #496 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #496 (line in Coconut source)
        @_coconut.property  #496 (line in Coconut source)
        def getLenientData(self) -> 'Either[str, _coconut_typevar_A_18]':  #496 (line in Coconut source)
            raise _coconut.NotImplementedError()  #496 (line in Coconut source)
else:  #496 (line in Coconut source)
    class _coconut_data_fields_LenientData(_coconut.NamedTuple("LenientData", [("getLenientData", 'Either[str, _coconut_typevar_A_18]')]), _coconut.typing.Generic[_coconut_typevar_A_18]):  #496 (line in Coconut source)
        __slots__ = ()  #496 (line in Coconut source)
class LenientData(_coconut_data_fields_LenientData[_coconut_typevar_A_18], _coconut.typing.Generic[_coconut_typevar_A_18]):  #496 (line in Coconut source)
    """
    newtype LenientData a = LenientData {getLenientData :: Either Text a}
    -- one that's there, but might not have been possible to parse
    """  #500 (line in Coconut source)

    __slots__ = ()  #496 (line in Coconut source)
    _coconut_is_data = True  #496 (line in Coconut source)
    __match_args__ = ('getLenientData',)  #496 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #496 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
    def __eq__(self, other):  #496 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #496 (line in Coconut source)
    def __hash__(self):  #496 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        getLenientData: Either[str, _coconut_typevar_A_18]  #496 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLenientData,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)

    @staticmethod  #502 (line in Coconut source)
    @_coconut_tco  #503 (line in Coconut source)
    def __parseUrlPiece__(s: str, *args: T.Any) -> Either[str, T.Any]:  #503 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #503 (line in Coconut source)
            LenientData(parseUrlPiece(_arg(args), s)))  #504 (line in Coconut source)


    @staticmethod  #507 (line in Coconut source)
    @_coconut_tco  #508 (line in Coconut source)
    def __parseQueryParam__(s: str, *args: T.Any) -> Either[str, T.Any]:  #508 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #508 (line in Coconut source)
            LenientData(parseQueryParam(_arg(args), s)))  #509 (line in Coconut source)


    @staticmethod  #512 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def __parseHeader__(s: bytes, *args: T.Any) -> Either[str, T.Any]:  #513 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #513 (line in Coconut source)
            LenientData(parseHeader(_arg(args), s)))  #514 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLenientData',))  #513 (line in Coconut source)

__all__ = [  #518 (line in Coconut source)
    "toUrlPiece",  #519 (line in Coconut source)
    "toQueryParam",  #520 (line in Coconut source)
    "toHeader",  #521 (line in Coconut source)
    "toEncodedUrlPiece",  #522 (line in Coconut source)
    "toEncodedQueryParam",  #523 (line in Coconut source)
    "toUrlPieces",  #524 (line in Coconut source)
    "toQueryParams",  #525 (line in Coconut source)
    "parseUrlPiece",  #526 (line in Coconut source)
    "runReader",  #527 (line in Coconut source)
    "parseQueryParam",  #528 (line in Coconut source)
    "parseHeader",  #529 (line in Coconut source)
    "parseUrlPieces",  #530 (line in Coconut source)
    "parseQueryParams",  #531 (line in Coconut source)
    "parseUrlPieceMaybe",  #532 (line in Coconut source)
    "parseHeaderMaybe",  #533 (line in Coconut source)
    "parseQueryParamMaybe",  #534 (line in Coconut source)
    "parseUrlPieceWithPrefix",  #535 (line in Coconut source)
    "parseHeaderWithPrefix",  #536 (line in Coconut source)
    "parseQueryParamWithPrefix",  #537 (line in Coconut source)
    "parseBoundedEnumOf",  #538 (line in Coconut source)
    "parseBoundedEnumOfI",  #539 (line in Coconut source)
    "parseBoundedTextData",  #540 (line in Coconut source)
    "parseBoundedUrlPiece",  #541 (line in Coconut source)
    "parseBoundedQueryParam",  #542 (line in Coconut source)
    "parseBoundedHeader",  #543 (line in Coconut source)
    "defaultParseError",  #544 (line in Coconut source)
    "parseMaybeTextData",  #545 (line in Coconut source)
    "showTextData",  #546 (line in Coconut source)
    "readTextData",  #547 (line in Coconut source)
    "LenientData"]  #548 (line in Coconut source)
