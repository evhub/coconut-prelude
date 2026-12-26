#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd32ec78

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Network/Wai/Middleware/ValidateHeaders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Middleware.ValidateHeaders (from the wai-extra package): finds
response headers that aren't valid, for use while an application's being
written.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #8 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status500  #9 (line in Coconut source)
from prelude.Network.Wai import Application  #10 (line in Coconut source)
from prelude.Network.Wai import Middleware  #10 (line in Coconut source)
from prelude.Network.Wai import Request  #10 (line in Coconut source)
from prelude.Network.Wai import Response  #10 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #10 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #10 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #10 (line in Coconut source)


class _coconut_union_InvalidHeaderReason(_coconut.union_base):  #21 (line in Coconut source)
    """
    data InvalidHeaderReason
        = InvalidOctetInHeaderName Word8 | InvalidOctetInHeaderValue Word8 | TrailingWhitespaceInHeaderValue
    """  #25 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InvalidOctetInHeaderName], _coconut.typing.Type[InvalidOctetInHeaderValue], _coconut.typing.Type[TrailingWhitespaceInHeaderValue]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InvalidHeaderReason]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('InvalidOctetInHeaderName', 'InvalidOctetInHeaderValue', 'TrailingWhitespaceInHeaderValue')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_InvalidHeaderReason = _coconut.class_named(_coconut_py_str('InvalidHeaderReason'))(_coconut_union_InvalidHeaderReason)  #21 (line in Coconut source)
class InvalidOctetInHeaderName(_coconut_union_InvalidHeaderReason, _coconut.NamedTuple("InvalidOctetInHeaderName", [("octet", 'int')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('octet',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        octet: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (octet,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('octet',))  #26 (line in Coconut source)
class InvalidOctetInHeaderValue(_coconut_union_InvalidHeaderReason, _coconut.NamedTuple("InvalidOctetInHeaderValue", [("octet", 'int')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('octet',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        octet: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (octet,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('octet',))  #27 (line in Coconut source)
class TrailingWhitespaceInHeaderValue(_coconut_union_InvalidHeaderReason, _coconut.collections.namedtuple("TrailingWhitespaceInHeaderValue", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)



if TYPE_CHECKING:  #21 (line in Coconut source)
    InvalidHeaderReason = InvalidOctetInHeaderName | InvalidOctetInHeaderValue | TrailingWhitespaceInHeaderValue  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_InvalidHeaderReason.__union_variants__ = (InvalidOctetInHeaderName, InvalidOctetInHeaderValue, TrailingWhitespaceInHeaderValue)  #21 (line in Coconut source)
    _coconut_union_InvalidHeaderReason.__union__ = _coconut_union_InvalidHeaderReason  #21 (line in Coconut source)
    InvalidHeaderReason = _coconut_union_InvalidHeaderReason  #21 (line in Coconut source)

class InvalidHeader(_coconut.NamedTuple("InvalidHeader", [("header", 'Header'), ("reason", 'InvalidHeaderReason')])):  #31 (line in Coconut source)
    """
    data InvalidHeader = InvalidHeader Header InvalidHeaderReason
    """  #34 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('header', 'reason')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        header: Header  #31 (line in Coconut source)
        reason: InvalidHeaderReason  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, reason,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'reason'))  #31 (line in Coconut source)

class ValidateHeadersSettings(_coconut.NamedTuple("ValidateHeadersSettings", [("onInvalidHeader", '_coconut.typing.Callable[[InvalidHeader], Middleware]')])):  #37 (line in Coconut source)
    """
    data ValidateHeadersSettings = ValidateHeadersSettings {onInvalidHeader :: InvalidHeader -> Middleware}
    """  #40 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('onInvalidHeader',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        onInvalidHeader: _coconut.typing.Callable[[InvalidHeader], Middleware]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (onInvalidHeader,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('onInvalidHeader',))  #37 (line in Coconut source)

def validateHeadersMiddleware(settings: ValidateHeadersSettings) -> Middleware:  #43 (line in Coconut source)
    """
    validateHeadersMiddleware :: ValidateHeadersSettings -> Middleware
    """  #46 (line in Coconut source)
    return lambda app: _coconut_partial(_validating, settings, app)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateHeadersMiddleware)  #43 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _validating(  #50 (line in Coconut source)
    settings: ValidateHeadersSettings,  #51 (line in Coconut source)
    app: Application,  #52 (line in Coconut source)
    req: Request,  #53 (line in Coconut source)
    respond: _coconut.typing.Callable[[Response], IO[ResponseReceived]]  #54 (line in Coconut source)
    ) -> IO[ResponseReceived]:  #55 (line in Coconut source)
    return _coconut_tail_call_of(app)(req, lambda res: (  #56 (line in Coconut source)
        respond(res)  #57 (line in Coconut source)
        if (problem := next(filter(None, map(_problem, responseHeaders(res))), None))  #58 (line in Coconut source)
        is None  #59 (line in Coconut source)
        else settings.onInvalidHeader(problem)(app)(req, respond)))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_validating)  #50 (line in Coconut source)


_DELIMITERS = frozenset(b'"(),/:;<=>?@[\\]{}')  #64 (line in Coconut source)


def _problem(header: Header) -> _coconut.typing.Optional[InvalidHeader]:  #67 (line in Coconut source)
    """What's wrong with a header, if anything is."""  #68 (line in Coconut source)
    name, value = header[0].original, header[1]  #69 (line in Coconut source)
    reasons: _coconut.typing.Iterable[InvalidHeaderReason] = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in  #70 (line in Coconut source)
        (lambda: [  #71 (line in Coconut source)
            InvalidOctetInHeaderName(octet)  #72 (line in Coconut source)
            for octet in name  #73 (line in Coconut source)
            if not 33 <= octet <= 126 or octet in _DELIMITERS],  #74 (line in Coconut source)
        lambda: [  #76 (line in Coconut source)
            InvalidOctetInHeaderValue(octet)  #77 (line in Coconut source)
            for octet in value  #78 (line in Coconut source)
            if (octet < 32 and octet != 9) or octet == 127],  #79 (line in Coconut source)
        lambda: ([TrailingWhitespaceInHeaderValue(),] if value != value.strip(b" \t") else [])))))  #81 (line in Coconut source)
    return next((InvalidHeader(header, reason) for reason in reasons), None)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem)  #67 (line in Coconut source)


def _show_octet(octet: int) -> str:  #86 (line in Coconut source)
    return (f"'{chr(octet)}' (0x{octet:02X})" if 33 <= octet <= 126 else f"0x{octet:02X}")  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_octet)  #86 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    def _show_reason(reason: InvalidHeaderReason) -> str:  #91 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #91 (line in Coconut source)
            if _coconut.isinstance(reason, InvalidOctetInHeaderName) or _coconut.isinstance(reason, InvalidOctetInHeaderValue) or _coconut.isinstance(reason, TrailingWhitespaceInHeaderValue):  #91 (line in Coconut source)
                pass  #91 (line in Coconut source)
            else:  #91 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #91 (line in Coconut source)
        if _coconut.isinstance(reason, InvalidOctetInHeaderName):  #93 (line in Coconut source)
            _coconut_case_octet_0 = reason.octet  #93 (line in Coconut source)
            return (f"Name contains invalid octet {_show_octet(_coconut_case_octet_0)}")  #94 (line in Coconut source)
        if _coconut.isinstance(reason, InvalidOctetInHeaderValue):  #96 (line in Coconut source)
            _coconut_case_octet_1 = reason.octet  #96 (line in Coconut source)
            return (f"Value contains invalid octet {_show_octet(_coconut_case_octet_1)}")  #97 (line in Coconut source)
        if _coconut.isinstance(reason, TrailingWhitespaceInHeaderValue):  #99 (line in Coconut source)
            return "Value contains trailing whitespace."  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": 'InvalidHeaderReason', "return": 'str'})  #91 (line in Coconut source)
    def _show_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, InvalidOctetInHeaderName):  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is InvalidOctetInHeaderName and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, InvalidOctetInHeaderName, 'InvalidOctetInHeaderName', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_octet = _coconut_match_temp_1[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                octet = _coconut_match_set_name_octet  #93 (line in Coconut source)

                return (f"Name contains invalid octet {_show_octet(octet)}")  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, InvalidOctetInHeaderValue):  #96 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is InvalidOctetInHeaderValue and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, InvalidOctetInHeaderValue, 'InvalidOctetInHeaderValue', 1)  #96 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_octet = _coconut_match_temp_3[0]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                octet = _coconut_match_set_name_octet  #96 (line in Coconut source)

                return (f"Value contains invalid octet {_show_octet(octet)}")  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TrailingWhitespaceInHeaderValue):  #99 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TrailingWhitespaceInHeaderValue and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, TrailingWhitespaceInHeaderValue, 'TrailingWhitespaceInHeaderValue', 0)  #99 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)

                return "Value contains trailing whitespace."  #99 (line in Coconut source)



        if _coconut_match_check_0 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_reason', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def _explained(problem: InvalidHeader) -> Response:  #102 (line in Coconut source)
    return _coconut_tail_call_of(responseLBS)(status500, [("Content-Type", "text/plain"),], b"".join([  #103 (line in Coconut source)
        b"Invalid response header found:\nIn header '",  #104 (line in Coconut source)
        problem.header[0].original,  #105 (line in Coconut source)
        b"' with value '",  #106 (line in Coconut source)
        problem.header[1],  #107 (line in Coconut source)
        b"': ",  #108 (line in Coconut source)
        _show_reason(problem.reason).encode(),  #109 (line in Coconut source)
        b"\nYou are seeing this error message because validateHeadersMiddleware is enabled."]))  #110 (line in Coconut source)


#: defaultValidateHeadersSettings :: ValidateHeadersSettings
#: -- responds with what's wrong instead
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explained)  #102 (line in Coconut source)


defaultValidateHeadersSettings: ValidateHeadersSettings = ValidateHeadersSettings(  #116 (line in Coconut source)
    lambda problem: lambda _app: lambda _req, respond: respond(_explained(problem)))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "InvalidHeaderReason",  #122 (line in Coconut source)
    "InvalidHeader",  #123 (line in Coconut source)
    "ValidateHeadersSettings",  #124 (line in Coconut source)
    "validateHeadersMiddleware",  #125 (line in Coconut source)
    "defaultValidateHeadersSettings",  #126 (line in Coconut source)
    "InvalidOctetInHeaderName",  #127 (line in Coconut source)
    "InvalidOctetInHeaderValue",  #128 (line in Coconut source)
    "TrailingWhitespaceInHeaderValue"]  #129 (line in Coconut source)
