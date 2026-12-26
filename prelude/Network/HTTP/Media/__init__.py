#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb3bd141e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/HTTP/Media/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Media (the http-media package): what to send, from an Accept
header and what there is, and how to read what was sent, from its Content-Type.

    kinds = [mediaType("text/html"), mediaType("application/json")]
    matchAccept(kinds, b"text/*;q=0.5, application/json") == Just(kinds[1])
    mapAcceptMedia([(kinds[0], html), (kinds[1], json)], accept)

It does the same for Charsets, Encodings, and Languages. The ones that there
are come first in order of preference, for when the header likes several as
much, and what there is in each list says which type to read the header as (a
list with nothing in it matches nothing).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import re as _re  #15 (line in Coconut source)

from functools import reduce as _reduce  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.foldable import traverse  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #23 (line in Coconut source)
from prelude.Network.HTTP.Media.Accept import Accept  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Network.HTTP.Media.Accept import hasExtensionParameters  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Network.HTTP.Media.Accept import matches  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Network.HTTP.Media.Accept import moreSpecificThan  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Network.HTTP.Media.Accept import parseAccept  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Network.HTTP.Media.Charset import Charset  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Network.HTTP.Media.Charset import charset  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Network.HTTP.Media.Encoding import Encoding  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Network.HTTP.Media.Encoding import encoding  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Network.HTTP.Media.Language import Language  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.HTTP.Media.Language import language  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.HTTP.Media.Language import toParts  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import MediaType  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import Parameters  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import addParameter  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import getParameter  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import hasParameter  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import mediaType  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.MediaType import mkMediaType  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.HTTP.Media.RenderHeader import RenderHeader  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Network.HTTP.Media.RenderHeader import renderHeader  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #44 (line in Coconut source)

# Qualities:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Quality(_coconut.typing.Tuple['_coconut_typevar_A_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('qualityData', 'qualityValue')  #49 (line in Coconut source)
        def __new__(cls, qualityData: '_coconut_typevar_A_0', qualityValue: 'int'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def qualityData(self) -> '_coconut_typevar_A_0':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def qualityValue(self) -> 'int':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Quality(_coconut.NamedTuple("Quality", [("qualityData", '_coconut_typevar_A_0'), ("qualityValue", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class Quality(_coconut_data_fields_Quality[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    data Quality a = Quality {qualityData :: a, qualityValue :: Word16}
    -- how much something is wanted, in thousandths
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('qualityData', 'qualityValue')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        qualityData: _coconut_typevar_A_0  #49 (line in Coconut source)
        qualityValue: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (qualityData, qualityValue,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @_coconut_tco  #55 (line in Coconut source)
    def __show__(self) -> str:  #55 (line in Coconut source)
        return _coconut_tail_call_of(self.__renderHeader__().decode)("latin-1")  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __repr__(self) -> str:  #57 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #57 (line in Coconut source)


    def __renderHeader__(self) -> bytes:  #59 (line in Coconut source)
        return (renderHeader(self.qualityData) + b";q=" + _show_quality(self.qualityValue))  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qualityData', 'qualityValue'))  #59 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _show_quality(q: int) -> bytes:  #64 (line in Coconut source)

        if q == 1000:  #66 (line in Coconut source)
            return b"1"  #66 (line in Coconut source)
        if q == 0:  #67 (line in Coconut source)
            return b"0"  #67 (line in Coconut source)
        return (b"0.%03d" % q).rstrip(b"0")  #68 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 q', {"q": 'int', "return": 'bytes'})  #64 (line in Coconut source)
    def _show_quality(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                if _coconut_match_args[0] == 1000:  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return b"1"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)

                return b"0"  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #68 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_0  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                q = _coconut_match_set_name_q  #68 (line in Coconut source)

                return _coconut_tail_call_of((b"0.%03d" % q).rstrip)(b"0")  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_quality', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




_quality_value = _re.compile(br"1(\.0{0,3})?|0(\.[0-9]{0,3})?")  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _read_quality(s: bytes) -> Maybe[int]:  #74 (line in Coconut source)
    if _quality_value.fullmatch(s):  #75 (line in Coconut source)
        return _coconut_tail_call_of(Just)(round(1000 * float(s)))  #75 (line in Coconut source)
    return nothing  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_quality)  #74 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)

def quality(x: _coconut_typevar_A_1, q: _coconut.typing.Union[bytes, str]) -> Quality[_coconut_typevar_A_1]:  #78 (line in Coconut source)
    """
    quality :: a -> ByteString -> Quality a
    -- quality(mediaType("text/html"), "0.5"), or a ValueError if it isn't one
    """  #82 (line in Coconut source)
    _coconut_case_match_to_0 = _read_quality(_to_bytes(q))  #83 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #84 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #84 (line in Coconut source)
        value = _coconut_sentinel  #84 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #84 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_1[0]  #84 (line in Coconut source)
            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
    if _coconut_case_match_check_0:  #84 (line in Coconut source)
        value = _coconut_match_set_name_value  #84 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
        return Quality(x, value)  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #86 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #86 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                _coconut_case_match_check_0 = True  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
            raise ValueError(f"Invalid quality value {q}")  #87 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #83 (line in Coconut source)
                _coconut.match_already_handled()  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #83 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quality)  #78 (line in Coconut source)


def qualityOrder(q: Quality[T.Any]) -> int:  #90 (line in Coconut source)
    """
    qualityOrder :: Quality a -> QualityOrder
    -- to compare how much two things are wanted, whatever they are
    """  #94 (line in Coconut source)
    return q.qualityValue  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualityOrder)  #90 (line in Coconut source)


def isAcceptable(q: Quality[T.Any]) -> bool:  #98 (line in Coconut source)
    """
    isAcceptable :: Quality a -> Bool
    -- whether it isn't ;q=0, for never
    """  #102 (line in Coconut source)
    return q.qualityValue != 0  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAcceptable)  #98 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #106 (line in Coconut source)

def maxQuality(x: _coconut_typevar_A_2) -> Quality[_coconut_typevar_A_2]:  #106 (line in Coconut source)
    """
    maxQuality :: a -> Quality a
    """  #109 (line in Coconut source)
    return Quality(x, 1000)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxQuality)  #106 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #113 (line in Coconut source)

def minQuality(x: _coconut_typevar_A_3) -> Quality[_coconut_typevar_A_3]:  #113 (line in Coconut source)
    """
    minQuality :: a -> Quality a
    """  #116 (line in Coconut source)
    return Quality(x, 0)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minQuality)  #113 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    def _most_specific(x: Quality[T.Any], y: Quality[T.Any]) -> Quality[T.Any]:  #120 (line in Coconut source)
        """What's said of the more specific one, and if neither is, both."""  #120 (line in Coconut source)

        if (moreSpecificThan)(x.qualityData, y.qualityData):  #123 (line in Coconut source)
            return x  #123 (line in Coconut source)
        if (moreSpecificThan)(y.qualityData, x.qualityData):  #124 (line in Coconut source)
            return y  #124 (line in Coconut source)
        return Quality(x.qualityData, x.qualityValue * y.qualityValue // 1000)  #125 (line in Coconut source)


# Parsing:


else:  #120 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Quality[T.Any]', "y": 'Quality[T.Any]', "return": 'Quality[T.Any]'})  #120 (line in Coconut source)
    def _most_specific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """What's said of the more specific one, and if neither is, both."""  #120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #123 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                y = _coconut_match_set_name_y  #123 (line in Coconut source)
                if (moreSpecificThan)(x.qualityData, y.qualityData):  #123 (line in Coconut source)

                    return x  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #124 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                y = _coconut_match_set_name_y  #124 (line in Coconut source)
                if (moreSpecificThan)(y.qualityData, x.qualityData):  #124 (line in Coconut source)

                    return y  #124 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_1 = False  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #125 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #125 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #125 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                x = _coconut_match_set_name_x  #125 (line in Coconut source)
                y = _coconut_match_set_name_y  #125 (line in Coconut source)

                return Quality(x.qualityData, x.qualityValue * y.qualityValue // 1000)  #125 (line in Coconut source)






        if _coconut_match_check_1 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _most_specific', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




if TYPE_CHECKING:  #131 (line in Coconut source)
    def _split_quality(s: bytes, extensions: bool) -> (_coconut.typing.Tuple[bytes, Maybe[bytes]]):  #131 (line in Coconut source)
        """An item of a header, without its quality, and that (which can have more parameters after it, for some)."""  #131 (line in Coconut source)

        if b";" not in s:  #134 (line in Coconut source)
            return (s, nothing)  #134 (line in Coconut source)
        before, _, last = s.rpartition(b";")  #136 (line in Coconut source)
        item, param = before.strip(b" \t"), last.strip(b" \t")  #137 (line in Coconut source)
        further = _split_quality(item, True) if extensions else (item, nothing)  #138 (line in Coconut source)
        return (  #139 (line in Coconut source)
            (item, Just(param[2:])) if param.startswith(b"q=")  #140 (line in Coconut source)
            else further if further[1] != nothing or not extensions  #141 (line in Coconut source)
            else (s, nothing))  #142 (line in Coconut source)


else:  #131 (line in Coconut source)
    @_coconut_match_params('0 s, extensions', {"s": 'bytes', "extensions": 'bool', "return": '(_coconut.typing.Tuple[bytes, Maybe[bytes]])'})  #131 (line in Coconut source)
    def _split_quality(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """An item of a header, without its quality, and that (which can have more parameters after it, for some)."""  #131 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_2:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                s = _coconut_match_set_name_s  #134 (line in Coconut source)
                if b";" not in s:  #134 (line in Coconut source)

                    return (s, nothing)  #134 (line in Coconut source)
                else:  #134 (line in Coconut source)
                    _coconut_match_check_2 = False  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("extensions" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #135 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("extensions")  #135 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #135 (line in Coconut source)
                _coconut_match_set_name_extensions = _coconut_match_temp_10  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_2 = True  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)
                s = _coconut_match_set_name_s  #135 (line in Coconut source)
                extensions = _coconut_match_set_name_extensions  #135 (line in Coconut source)

                before, _, last = s.rpartition(b";")  #136 (line in Coconut source)
                item, param = before.strip(b" \t"), last.strip(b" \t")  #137 (line in Coconut source)
                further = _split_quality(item, True) if extensions else (item, nothing)  #138 (line in Coconut source)
                return ((item, Just(param[2:])) if param.startswith(b"q=")  #140 (line in Coconut source)
                    else further if further[1] != nothing or not extensions  #141 (line in Coconut source)
                    else (s, nothing))  #142 (line in Coconut source)



        if _coconut_match_check_2 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _split_quality', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def _parse_item(tp: T.Type[_coconut_typevar_A_4], s: bytes) -> Maybe[Quality[_coconut_typevar_A_4]]:  #146 (line in Coconut source)
    _coconut_where_item_0, _coconut_where_q_0 = _split_quality(s, hasExtensionParameters(tp))  #150 (line in Coconut source)


    return _coconut_tail_call_of((bind))(maybe(Just(1000), _read_quality, _coconut_where_q_0),  #147 (line in Coconut source)
        (lambda value: fmap(lambda x: Quality(x, value), parseAccept(tp, _coconut_where_item_0))))  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_item)  #146 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def parseQuality(tp: T.Type[_coconut_typevar_A_5], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut.typing.Sequence[Quality[_coconut_typevar_A_5]]]:  #153 (line in Coconut source)
    """
    parseQuality :: Accept a => ByteString -> Maybe [Quality a]
    -- parseQuality(MediaType, b"text/html, text/*;q=0.5")
    """  #157 (line in Coconut source)
    _coconut_where_items_0 = [  #159 (line in Coconut source)
        item.strip(b" \t") for item in _to_bytes(s).split(b",") if item.strip(b" \t")]  #160 (line in Coconut source)


    # Matching:


    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(_parse_item, tp), _coconut_where_items_0 or [b"",]), nothing)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQuality)  #153 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _quality_of(option: T.Any, accepted: _coconut.typing.Sequence[Quality[T.Any]]) -> _coconut.typing.Optional[Quality[T.Any]]:  #167 (line in Coconut source)
    """What a header says of something there is, if it says anything."""  #168 (line in Coconut source)
    _coconut_where_fits_0 = [q for q in reversed(accepted) if (matches)(option, q.qualityData)]  #170 (line in Coconut source)


    if _coconut_where_fits_0:  #169 (line in Coconut source)
        return _coconut_tail_call_of(_reduce)(_most_specific, _coconut_where_fits_0)  #169 (line in Coconut source)
    return None  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quality_of)  #167 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def mapQuality(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_0])], accepted: _coconut.typing.Sequence[Quality[_coconut_typevar_A_6]]) -> Maybe[_coconut_typevar_B_0]:  #173 (line in Coconut source)
    """
    mapQuality :: Accept a => [(a, b)] -> [Quality a] -> Maybe b
    """  #176 (line in Coconut source)
    _coconut_where_found_0 = [  #178 (line in Coconut source)
        (q, result)  #179 (line in Coconut source)
        for q,  #180 (line in Coconut source)
        result in [(_quality_of(x, accepted), result) for x, result in options]  #181 (line in Coconut source)
        if q is not None]  #182 (line in Coconut source)
    _coconut_where_best_0 = max(  #184 (line in Coconut source)
        _coconut_where_found_0,  #185 (line in Coconut source)
        key=(((lambda _coconut_obj: _coconut_obj[0].qualityValue) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (0))), _coconut.operator.attrgetter("qualityValue")))),  #186 (line in Coconut source)
        default=(Quality(None, 0), T.cast(T.Any, None)))  #187 (line in Coconut source)


    if _coconut_where_found_0 and isAcceptable(_coconut_where_best_0[0]):  #177 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_best_0[1])  #177 (line in Coconut source)
    return nothing  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapQuality)  #173 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def matchQuality(options: _coconut.typing.Sequence[_coconut_typevar_A_7], accepted: _coconut.typing.Sequence[Quality[_coconut_typevar_A_7]]) -> Maybe[_coconut_typevar_A_7]:  #191 (line in Coconut source)
    """
    matchQuality :: Accept a => [a] -> [Quality a] -> Maybe a
    -- the one that's wanted the most, and the first if there are several
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(mapQuality)([(x, x) for x in options], accepted)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchQuality)  #191 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def mapAccept(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_1])], accept: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_B_1]:  #199 (line in Coconut source)
    """
    mapAccept :: Accept a => [(a, b)] -> ByteString -> Maybe b
    """  #202 (line in Coconut source)
    if options:  #205 (line in Coconut source)
        return _coconut_tail_call_of((bind))(parseQuality(type(options[0][0]), accept), _coconut_partial(mapQuality, options))  #204 (line in Coconut source)
    return nothing  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccept)  #199 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def matchAccept(options: _coconut.typing.Sequence[_coconut_typevar_A_9], accept: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_9]:  #210 (line in Coconut source)
    """
    matchAccept :: Accept a => [a] -> ByteString -> Maybe a
    -- which of these to send, for an Accept header
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(mapAccept)([(x, x) for x in options], accept)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAccept)  #210 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def mapContent(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_2])], content: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_B_2]:  #218 (line in Coconut source)
    """
    mapContent :: Accept a => [(a, b)] -> ByteString -> Maybe b
    """  #221 (line in Coconut source)
    if options:  #226 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #222 (line in Coconut source)
            nothing,  #223 (line in Coconut source)
            lambda sent: listToMaybe([result for x, result in options if (matches)(sent, x)]),  #224 (line in Coconut source)
            parseAccept(type(options[0][0]), _to_bytes(content)))  #225 (line in Coconut source)
    return nothing  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContent)  #218 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def matchContent(options: _coconut.typing.Sequence[_coconut_typevar_A_11], content: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_11]:  #229 (line in Coconut source)
    """
    matchContent :: Accept a => [a] -> ByteString -> Maybe a
    -- which of these something is, from its Content-Type
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(mapContent)([(x, x) for x in options], content)  #234 (line in Coconut source)


#: mapAcceptMedia :: [(MediaType, b)] -> ByteString -> Maybe b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchContent)  #229 (line in Coconut source)


mapAcceptMedia = mapAccept  #238 (line in Coconut source)
#: mapAcceptCharset :: [(Charset, b)] -> ByteString -> Maybe b
mapAcceptCharset = mapAccept  #240 (line in Coconut source)
#: mapAcceptEncoding :: [(Encoding, b)] -> ByteString -> Maybe b
mapAcceptEncoding = mapAccept  #242 (line in Coconut source)
#: mapAcceptLanguage :: [(Language, b)] -> ByteString -> Maybe b
mapAcceptLanguage = mapAccept  #244 (line in Coconut source)
#: mapAcceptBytes :: [(ByteString, b)] -> ByteString -> Maybe b
mapAcceptBytes = mapAccept  #246 (line in Coconut source)
#: mapContentMedia :: [(MediaType, b)] -> ByteString -> Maybe b
mapContentMedia = mapContent  #248 (line in Coconut source)
#: mapContentCharset :: [(Charset, b)] -> ByteString -> Maybe b
mapContentCharset = mapContent  #250 (line in Coconut source)
#: mapContentEncoding :: [(Encoding, b)] -> ByteString -> Maybe b
mapContentEncoding = mapContent  #252 (line in Coconut source)
#: mapContentLanguage :: [(Language, b)] -> ByteString -> Maybe b
mapContentLanguage = mapContent  #254 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "Accept",  #258 (line in Coconut source)
    "hasExtensionParameters",  #259 (line in Coconut source)
    "matches",  #260 (line in Coconut source)
    "moreSpecificThan",  #261 (line in Coconut source)
    "parseAccept",  #262 (line in Coconut source)
    "Charset",  #263 (line in Coconut source)
    "charset",  #264 (line in Coconut source)
    "Encoding",  #265 (line in Coconut source)
    "encoding",  #266 (line in Coconut source)
    "Language",  #267 (line in Coconut source)
    "language",  #268 (line in Coconut source)
    "toParts",  #269 (line in Coconut source)
    "MediaType",  #270 (line in Coconut source)
    "Parameters",  #271 (line in Coconut source)
    "addParameter",  #272 (line in Coconut source)
    "getParameter",  #273 (line in Coconut source)
    "hasParameter",  #274 (line in Coconut source)
    "mediaType",  #275 (line in Coconut source)
    "mkMediaType",  #276 (line in Coconut source)
    "RenderHeader",  #277 (line in Coconut source)
    "renderHeader",  #278 (line in Coconut source)
    "Quality",  #279 (line in Coconut source)
    "quality",  #280 (line in Coconut source)
    "qualityOrder",  #281 (line in Coconut source)
    "isAcceptable",  #282 (line in Coconut source)
    "maxQuality",  #283 (line in Coconut source)
    "minQuality",  #284 (line in Coconut source)
    "parseQuality",  #285 (line in Coconut source)
    "mapQuality",  #286 (line in Coconut source)
    "matchQuality",  #287 (line in Coconut source)
    "mapAccept",  #288 (line in Coconut source)
    "matchAccept",  #289 (line in Coconut source)
    "mapContent",  #290 (line in Coconut source)
    "matchContent",  #291 (line in Coconut source)
    "mapAcceptMedia",  #292 (line in Coconut source)
    "mapAcceptCharset",  #293 (line in Coconut source)
    "mapAcceptEncoding",  #294 (line in Coconut source)
    "mapAcceptLanguage",  #295 (line in Coconut source)
    "mapAcceptBytes",  #296 (line in Coconut source)
    "mapContentMedia",  #297 (line in Coconut source)
    "mapContentCharset",  #298 (line in Coconut source)
    "mapContentEncoding",  #299 (line in Coconut source)
    "mapContentLanguage"]  #300 (line in Coconut source)
