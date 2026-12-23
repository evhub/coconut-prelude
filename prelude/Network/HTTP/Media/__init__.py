#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbadb56a0

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import re as _re  #15 (line in Coconut source)

from functools import reduce as _reduce  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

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
    class _coconut_data_fields_Quality(_coconut.typing.NamedTuple("Quality", [("qualityData", '_coconut_typevar_A_0'), ("qualityValue", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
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
        return renderHeader(self.qualityData) + b";q=" + _show_quality(self.qualityValue)  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('qualityData', 'qualityValue'))  #59 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _show_quality(q: int) -> bytes:  #62 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('0 q', {"q": 'int', "return": 'bytes'})  #63 (line in Coconut source)
    def _show_quality(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                if _coconut_match_args[0] == 1000:  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return b"1"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)

                return b"0"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #66 (line in Coconut source)
                q = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #66 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_temp_0  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                q = _coconut_match_set_name_q  #66 (line in Coconut source)

                return _coconut_tail_call_of((b"0.%03d" % q).rstrip)(b"0")  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_quality:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




_quality_value = _re.compile(br"1(\.0{0,3})?|0(\.[0-9]{0,3})?")  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _read_quality(s: bytes) -> Maybe[int]:  #72 (line in Coconut source)
    if _quality_value.fullmatch(s):  #73 (line in Coconut source)
        return _coconut_tail_call_of(Just)(round(1000 * float(s)))  #73 (line in Coconut source)
    return nothing  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_quality)  #72 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

def quality(x: _coconut_typevar_A_1, q: _coconut.typing.Union[bytes, str]) -> Quality[_coconut_typevar_A_1]:  #76 (line in Coconut source)
    """
    quality :: a -> ByteString -> Quality a
    -- quality(mediaType("text/html"), "0.5"), or a ValueError if it isn't one
    """  #80 (line in Coconut source)
    _coconut_case_match_to_0 = _read_quality(_to_bytes(q))  #81 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #82 (line in Coconut source)
        value = _coconut_sentinel  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #82 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_1[0]  #82 (line in Coconut source)
            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_0:  #82 (line in Coconut source)
        value = _coconut_match_set_name_value  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
        return Quality(x, value)  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #84 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            raise ValueError(f"Invalid quality value {q}")  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quality)  #76 (line in Coconut source)


def qualityOrder(q: Quality[T.Any]) -> int:  #88 (line in Coconut source)
    """
    qualityOrder :: Quality a -> QualityOrder
    -- to compare how much two things are wanted, whatever they are
    """  #92 (line in Coconut source)
    return q.qualityValue  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualityOrder)  #88 (line in Coconut source)


def isAcceptable(q: Quality[T.Any]) -> bool:  #96 (line in Coconut source)
    """
    isAcceptable :: Quality a -> Bool
    -- whether it isn't ;q=0, for never
    """  #100 (line in Coconut source)
    return q.qualityValue != 0  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAcceptable)  #96 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #104 (line in Coconut source)

def maxQuality(x: _coconut_typevar_A_2) -> Quality[_coconut_typevar_A_2]:  #104 (line in Coconut source)
    """
    maxQuality :: a -> Quality a
    """  #107 (line in Coconut source)
    return Quality(x, 1000)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxQuality)  #104 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #111 (line in Coconut source)

def minQuality(x: _coconut_typevar_A_3) -> Quality[_coconut_typevar_A_3]:  #111 (line in Coconut source)
    """
    minQuality :: a -> Quality a
    """  #114 (line in Coconut source)
    return Quality(x, 0)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minQuality)  #111 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    def _most_specific(x: Quality[T.Any], y: Quality[T.Any]) -> Quality[T.Any]:  #118 (line in Coconut source)
        """What's said of the more specific one, and if neither is, both."""  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Quality[T.Any]', "y": 'Quality[T.Any]', "return": 'Quality[T.Any]'})  #118 (line in Coconut source)
    def _most_specific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """What's said of the more specific one, and if neither is, both."""  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #121 (line in Coconut source)
                x = _coconut_sentinel  #121 (line in Coconut source)
                y = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_4  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                y = _coconut_match_set_name_y  #121 (line in Coconut source)
                if (moreSpecificThan)(x.qualityData, y.qualityData):  #121 (line in Coconut source)

                    return x  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
                y = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                y = _coconut_match_set_name_y  #122 (line in Coconut source)
                if (moreSpecificThan)(y.qualityData, x.qualityData):  #122 (line in Coconut source)

                    return y  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_1 = False  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #123 (line in Coconut source)
                x = _coconut_sentinel  #123 (line in Coconut source)
                y = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #123 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #123 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                y = _coconut_match_set_name_y  #123 (line in Coconut source)

                return Quality(x.qualityData, x.qualityValue * y.qualityValue // 1000)  #123 (line in Coconut source)


# Parsing:



        if _coconut_match_check_1 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _most_specific:', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    def _split_quality(s: bytes, extensions: bool) -> (_coconut.typing.Tuple[bytes, Maybe[bytes]]):  #129 (line in Coconut source)
        """An item of a header, without its quality, and that (which can have more parameters after it, for some)."""  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('0 s, extensions', {"s": 'bytes', "extensions": 'bool', "return": '(_coconut.typing.Tuple[bytes, Maybe[bytes]])'})  #129 (line in Coconut source)
    def _split_quality(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """An item of a header, without its quality, and that (which can have more parameters after it, for some)."""  #129 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_2:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #132 (line in Coconut source)
                s = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("s" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[0]  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                s = _coconut_match_set_name_s  #132 (line in Coconut source)
                if b";" not in s:  #132 (line in Coconut source)

                    return (s, nothing)  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_2 = False  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #133 (line in Coconut source)
                _coconut_match_set_name_extensions = _coconut_sentinel  #133 (line in Coconut source)
                s = _coconut_sentinel  #133 (line in Coconut source)
                extensions = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("extensions" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("extensions")  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #133 (line in Coconut source)
                _coconut_match_set_name_extensions = _coconut_match_temp_10  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                s = _coconut_match_set_name_s  #133 (line in Coconut source)
                extensions = _coconut_match_set_name_extensions  #133 (line in Coconut source)

                before, _, last = s.rpartition(b";")  #134 (line in Coconut source)
                item, param = before.strip(b" \t"), last.strip(b" \t")  #135 (line in Coconut source)
                further = _split_quality(item, True) if extensions else (item, nothing)  #136 (line in Coconut source)
                return (  #137 (line in Coconut source)
                    (item, Just(param[2:])) if param.startswith(b"q=")  #138 (line in Coconut source)
                    else further if further[1] != nothing or not extensions  #139 (line in Coconut source)
                    else (s, nothing))  #140 (line in Coconut source)



        if _coconut_match_check_2 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _split_quality:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def _parse_item(tp: T.Type[_coconut_typevar_A_4], s: bytes) -> Maybe[Quality[_coconut_typevar_A_4]]:  #144 (line in Coconut source)
    _coconut_where_item_0, _coconut_where_q_0 = _split_quality(s, hasExtensionParameters(tp))  #146 (line in Coconut source)


    return _coconut_tail_call_of((bind))(maybe(Just(1000), _read_quality, _coconut_where_q_0), (lambda value: fmap(lambda x: Quality(x, value), parseAccept(tp, _coconut_where_item_0))))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_item)  #144 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def parseQuality(tp: T.Type[_coconut_typevar_A_5], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut.typing.Sequence[Quality[_coconut_typevar_A_5]]]:  #149 (line in Coconut source)
    """
    parseQuality :: Accept a => ByteString -> Maybe [Quality a]
    -- parseQuality(MediaType, b"text/html, text/*;q=0.5")
    """  #153 (line in Coconut source)
    _coconut_where_items_0 = [item.strip(b" \t") for item in _to_bytes(s).split(b",") if item.strip(b" \t")]  #155 (line in Coconut source)


# Matching:


    return _coconut_tail_call_of(asTypeOf)(traverse(_coconut_partial(_parse_item, tp), _coconut_where_items_0 or [b"",]), nothing)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQuality)  #149 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _quality_of(option: T.Any, accepted: _coconut.typing.Sequence[Quality[T.Any]]) -> _coconut.typing.Optional[Quality[T.Any]]:  #161 (line in Coconut source)
    """What a header says of something there is, if it says anything."""  #162 (line in Coconut source)
    _coconut_where_fits_0 = [q for q in reversed(accepted) if (matches)(option, q.qualityData)]  #164 (line in Coconut source)


    if _coconut_where_fits_0:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_reduce)(_most_specific, _coconut_where_fits_0)  #163 (line in Coconut source)
    return None  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quality_of)  #161 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def mapQuality(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_0])], accepted: _coconut.typing.Sequence[Quality[_coconut_typevar_A_6]]) -> Maybe[_coconut_typevar_B_0]:  #167 (line in Coconut source)
    """
    mapQuality :: Accept a => [(a, b)] -> [Quality a] -> Maybe b
    """  #170 (line in Coconut source)
    _coconut_where_found_0 = [  #172 (line in Coconut source)
        (q, result) for q, result in [(_quality_of(x, accepted), result) for x, result in options] if q is not None]  #173 (line in Coconut source)
    _coconut_where_best_0 = max(_coconut_where_found_0, key=(((lambda _coconut_obj: _coconut_obj[0].qualityValue) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (0))), _coconut.operator.attrgetter("qualityValue")))), default=(Quality(None, 0), T.cast(T.Any, None)))  #175 (line in Coconut source)


    if _coconut_where_found_0 and isAcceptable(_coconut_where_best_0[0]):  #171 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_best_0[1])  #171 (line in Coconut source)
    return nothing  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapQuality)  #167 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def matchQuality(options: _coconut.typing.Sequence[_coconut_typevar_A_7], accepted: _coconut.typing.Sequence[Quality[_coconut_typevar_A_7]]) -> Maybe[_coconut_typevar_A_7]:  #178 (line in Coconut source)
    """
    matchQuality :: Accept a => [a] -> [Quality a] -> Maybe a
    -- the one that's wanted the most, and the first if there are several
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(mapQuality)([(x, x) for x in options], accepted)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchQuality)  #178 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def mapAccept(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_B_1])], accept: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_B_1]:  #186 (line in Coconut source)
    """
    mapAccept :: Accept a => [(a, b)] -> ByteString -> Maybe b
    """  #189 (line in Coconut source)
    if options:  #190 (line in Coconut source)
        return _coconut_tail_call_of((bind))(parseQuality(type(options[0][0]), accept), _coconut_partial(mapQuality, options))  #190 (line in Coconut source)
    return nothing  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccept)  #186 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def matchAccept(options: _coconut.typing.Sequence[_coconut_typevar_A_9], accept: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_9]:  #193 (line in Coconut source)
    """
    matchAccept :: Accept a => [a] -> ByteString -> Maybe a
    -- which of these to send, for an Accept header
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(mapAccept)([(x, x) for x in options], accept)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchAccept)  #193 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def mapContent(options: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_2])], content: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_B_2]:  #201 (line in Coconut source)
    """
    mapContent :: Accept a => [(a, b)] -> ByteString -> Maybe b
    """  #204 (line in Coconut source)
    if options:  #209 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #205 (line in Coconut source)
            nothing,  #206 (line in Coconut source)
            lambda sent: listToMaybe([result for x, result in options if (matches)(sent, x)]),  #207 (line in Coconut source)
            parseAccept(type(options[0][0]), _to_bytes(content)))  #208 (line in Coconut source)
    return nothing  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContent)  #201 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def matchContent(options: _coconut.typing.Sequence[_coconut_typevar_A_11], content: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_11]:  #212 (line in Coconut source)
    """
    matchContent :: Accept a => [a] -> ByteString -> Maybe a
    -- which of these something is, from its Content-Type
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(mapContent)([(x, x) for x in options], content)  #217 (line in Coconut source)


#: mapAcceptMedia :: [(MediaType, b)] -> ByteString -> Maybe b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchContent)  #212 (line in Coconut source)


mapAcceptMedia = mapAccept  #221 (line in Coconut source)
#: mapAcceptCharset :: [(Charset, b)] -> ByteString -> Maybe b
mapAcceptCharset = mapAccept  #223 (line in Coconut source)
#: mapAcceptEncoding :: [(Encoding, b)] -> ByteString -> Maybe b
mapAcceptEncoding = mapAccept  #225 (line in Coconut source)
#: mapAcceptLanguage :: [(Language, b)] -> ByteString -> Maybe b
mapAcceptLanguage = mapAccept  #227 (line in Coconut source)
#: mapAcceptBytes :: [(ByteString, b)] -> ByteString -> Maybe b
mapAcceptBytes = mapAccept  #229 (line in Coconut source)
#: mapContentMedia :: [(MediaType, b)] -> ByteString -> Maybe b
mapContentMedia = mapContent  #231 (line in Coconut source)
#: mapContentCharset :: [(Charset, b)] -> ByteString -> Maybe b
mapContentCharset = mapContent  #233 (line in Coconut source)
#: mapContentEncoding :: [(Encoding, b)] -> ByteString -> Maybe b
mapContentEncoding = mapContent  #235 (line in Coconut source)
#: mapContentLanguage :: [(Language, b)] -> ByteString -> Maybe b
mapContentLanguage = mapContent  #237 (line in Coconut source)


__all__ = [  #240 (line in Coconut source)
    "Accept",  #241 (line in Coconut source)
    "hasExtensionParameters",  #242 (line in Coconut source)
    "matches",  #243 (line in Coconut source)
    "moreSpecificThan",  #244 (line in Coconut source)
    "parseAccept",  #245 (line in Coconut source)
    "Charset",  #246 (line in Coconut source)
    "charset",  #247 (line in Coconut source)
    "Encoding",  #248 (line in Coconut source)
    "encoding",  #249 (line in Coconut source)
    "Language",  #250 (line in Coconut source)
    "language",  #251 (line in Coconut source)
    "toParts",  #252 (line in Coconut source)
    "MediaType",  #253 (line in Coconut source)
    "Parameters",  #254 (line in Coconut source)
    "addParameter",  #255 (line in Coconut source)
    "getParameter",  #256 (line in Coconut source)
    "hasParameter",  #257 (line in Coconut source)
    "mediaType",  #258 (line in Coconut source)
    "mkMediaType",  #259 (line in Coconut source)
    "RenderHeader",  #260 (line in Coconut source)
    "renderHeader",  #261 (line in Coconut source)
    "Quality",  #262 (line in Coconut source)
    "quality",  #263 (line in Coconut source)
    "qualityOrder",  #264 (line in Coconut source)
    "isAcceptable",  #265 (line in Coconut source)
    "maxQuality",  #266 (line in Coconut source)
    "minQuality",  #267 (line in Coconut source)
    "parseQuality",  #268 (line in Coconut source)
    "mapQuality",  #269 (line in Coconut source)
    "matchQuality",  #270 (line in Coconut source)
    "mapAccept",  #271 (line in Coconut source)
    "matchAccept",  #272 (line in Coconut source)
    "mapContent",  #273 (line in Coconut source)
    "matchContent",  #274 (line in Coconut source)
    "mapAcceptMedia",  #275 (line in Coconut source)
    "mapAcceptCharset",  #276 (line in Coconut source)
    "mapAcceptEncoding",  #277 (line in Coconut source)
    "mapAcceptLanguage",  #278 (line in Coconut source)
    "mapAcceptBytes",  #279 (line in Coconut source)
    "mapContentMedia",  #280 (line in Coconut source)
    "mapContentCharset",  #281 (line in Coconut source)
    "mapContentEncoding",  #282 (line in Coconut source)
    "mapContentLanguage"]  #283 (line in Coconut source)
