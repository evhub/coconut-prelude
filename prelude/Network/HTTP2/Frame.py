#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fa4cf2c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/HTTP2/Frame.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.Frame (from the http2 package): the frames that an HTTP/2
connection is made of, and their bytes.

    frame = encodeFrame(encodeInfo(setEndStream, 1), DataFrame(b"hello"))
    frame == b"\\x00\\x00\\x05\\x00\\x01\\x00\\x00\\x00\\x01hello"
    decodeFrame(frame) == Right(Frame(FrameHeader(5, 1, 1), DataFrame(b"hello")))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import struct as _struct  #10 (line in Coconut source)

from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


def _shown(cls: str, names: _coconut.typing.Sequence[str], i: int) -> str:  #16 (line in Coconut source)
    return names[i] if i < len(names) else f"{cls} {i}"  #17 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #16 (line in Coconut source)


@deriving(Ord)  #23 (line in Coconut source)
class ErrorCode(_coconut.NamedTuple("ErrorCode", [("code", 'int')])):  #24 (line in Coconut source)
    """
    newtype ErrorCode = ErrorCode Word32
    -- whose names (NoError, ProtocolError, …) are values here
    """  #28 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('code',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        code: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    def __show__(self) -> str:  #30 (line in Coconut source)
        return _coconut_tail_call_of(_shown)("ErrorCode", _ERRORS, self.code)  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #30 (line in Coconut source)

_ERRORS = (  #33 (line in Coconut source)
    "NoError",  #34 (line in Coconut source)
    "ProtocolError",  #35 (line in Coconut source)
    "InternalError",  #36 (line in Coconut source)
    "FlowControlError",  #37 (line in Coconut source)
    "SettingsTimeout",  #38 (line in Coconut source)
    "StreamClosed",  #39 (line in Coconut source)
    "FrameSizeError",  #40 (line in Coconut source)
    "RefusedStream",  #41 (line in Coconut source)
    "Cancel",  #42 (line in Coconut source)
    "CompressionError",  #43 (line in Coconut source)
    "ConnectError",  #44 (line in Coconut source)
    "EnhanceYourCalm",  #45 (line in Coconut source)
    "InadequateSecurity",  #46 (line in Coconut source)
    "HTTP11Required")  #47 (line in Coconut source)
NoError: ErrorCode = ErrorCode(0)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
ProtocolError: ErrorCode = ErrorCode(1)  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
InternalError: ErrorCode = ErrorCode(2)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
FlowControlError: ErrorCode = ErrorCode(3)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
SettingsTimeout: ErrorCode = ErrorCode(4)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
StreamClosed: ErrorCode = ErrorCode(5)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
FrameSizeError: ErrorCode = ErrorCode(6)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
RefusedStream: ErrorCode = ErrorCode(7)  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
Cancel: ErrorCode = ErrorCode(8)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
CompressionError: ErrorCode = ErrorCode(9)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
ConnectError: ErrorCode = ErrorCode(10)  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
EnhanceYourCalm: ErrorCode = ErrorCode(11)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
InadequateSecurity: ErrorCode = ErrorCode(12)  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
HTTP11Required: ErrorCode = ErrorCode(13)  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


def fromErrorCode(code: ErrorCode) -> int:  #65 (line in Coconut source)
    """
    fromErrorCode :: ErrorCode -> Word32
    """  #68 (line in Coconut source)
    return code.code  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromErrorCode)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def toErrorCode(code: int) -> ErrorCode:  #72 (line in Coconut source)
    """
    toErrorCode :: Word32 -> ErrorCode
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(ErrorCode)(code)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toErrorCode)  #72 (line in Coconut source)


class FrameDecodeError(Exception):  #79 (line in Coconut source)
    """
    data FrameDecodeError = FrameDecodeError ErrorCode StreamId ShortByteString
    -- an exception
    """  #83 (line in Coconut source)
    __match_args__ = ("code", "streamId", "reason")  #84 (line in Coconut source)

    def __init__(self, code: ErrorCode, streamId: int, reason: bytes):  #86 (line in Coconut source)
        super().__init__(code, streamId, reason)  #87 (line in Coconut source)
        self.code = code  # NOQA (an exception is a class)  #88 (line in Coconut source)
        self.streamId = streamId  # NOQA (an exception is a class)  #89 (line in Coconut source)
        self.reason = reason  # NOQA (an exception is a class)  #90 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #92 (line in Coconut source)
        return ((_coconut.isinstance)(other, FrameDecodeError) and self.args == other.args)  #93 (line in Coconut source)


    def __hash__(self) -> int:  #96 (line in Coconut source)
        return hash(self.args)  #96 (line in Coconut source)


    # Settings:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #96 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

@deriving(Ord)  #102 (line in Coconut source)
class SettingsKey(_coconut.NamedTuple("SettingsKey", [("key", 'int')])):  #103 (line in Coconut source)
    """
    newtype SettingsKey = SettingsKey Word16
    """  #106 (line in Coconut source)

    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('key',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        key: int  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)

    @_coconut_tco  #108 (line in Coconut source)
    def __show__(self) -> str:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_shown)("SettingsKey", _SETTINGS, self.key)  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #108 (line in Coconut source)

_SETTINGS = (  #111 (line in Coconut source)
    "SettingsKey 0",  #112 (line in Coconut source)
    "SettingsTokenHeaderTableSize",  #113 (line in Coconut source)
    "SettingsEnablePush",  #114 (line in Coconut source)
    "SettingsMaxConcurrentStreams",  #115 (line in Coconut source)
    "SettingsInitialWindowSize",  #116 (line in Coconut source)
    "SettingsMaxFrameSize",  #117 (line in Coconut source)
    "SettingsMaxHeaderListSize")  #118 (line in Coconut source)
SettingsTokenHeaderTableSize: SettingsKey = SettingsKey(1)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
SettingsEnablePush: SettingsKey = SettingsKey(2)  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
SettingsMaxConcurrentStreams: SettingsKey = SettingsKey(3)  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
SettingsInitialWindowSize: SettingsKey = SettingsKey(4)  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
SettingsMaxFrameSize: SettingsKey = SettingsKey(5)  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
SettingsMaxHeaderListSize: SettingsKey = SettingsKey(6)  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


def fromSettingsKey(key: SettingsKey) -> int:  #128 (line in Coconut source)
    """
    fromSettingsKey :: SettingsKey -> Word16
    """  #131 (line in Coconut source)
    return key.key  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSettingsKey)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def toSettingsKey(key: int) -> SettingsKey:  #135 (line in Coconut source)
    """
    toSettingsKey :: Word16 -> SettingsKey
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(SettingsKey)(key)  #139 (line in Coconut source)


#: type SettingsValue = Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSettingsKey)  #135 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    SettingsValue = _coconut.TypeAliasType("SettingsValue", 'int')  # type: _coconut.typing.TypeAlias  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    SettingsValue = _coconut_type_alias('SettingsValue', 'int', _coconut.globals())  #143 (line in Coconut source)

#: type SettingsList = [(SettingsKey, SettingsValue)]
if TYPE_CHECKING:  #145 (line in Coconut source)
    SettingsList = _coconut.TypeAliasType("SettingsList", '_coconut.typing.Sequence[(_coconut.typing.Tuple[SettingsKey, SettingsValue])]')  # type: _coconut.typing.TypeAlias  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    SettingsList = _coconut_type_alias('SettingsList', '_coconut.typing.Sequence[(_coconut.typing.Tuple[SettingsKey, SettingsValue])]', _coconut.globals())  #145 (line in Coconut source)



# Streams:

#: type StreamId = Int
if TYPE_CHECKING:  #151 (line in Coconut source)
    StreamId = _coconut.TypeAliasType("StreamId", 'int')  # type: _coconut.typing.TypeAlias  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    StreamId = _coconut_type_alias('StreamId', 'int', _coconut.globals())  #151 (line in Coconut source)

#: type WindowSize = Int
if TYPE_CHECKING:  #153 (line in Coconut source)
    WindowSize = _coconut.TypeAliasType("WindowSize", 'int')  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    WindowSize = _coconut_type_alias('WindowSize', 'int', _coconut.globals())  #153 (line in Coconut source)


#: defaultWindowSize :: WindowSize
defaultWindowSize: WindowSize = 65535  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)
#: maxWindowSize :: WindowSize
maxWindowSize: WindowSize = 2**31 - 1  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


def isWindowOverflow(window: WindowSize) -> bool:  #161 (line in Coconut source)
    """
    isWindowOverflow :: WindowSize -> Bool
    """  #164 (line in Coconut source)
    return window > maxWindowSize  #165 (line in Coconut source)


#: recommendedConcurrency :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWindowOverflow)  #161 (line in Coconut source)


recommendedConcurrency: int = 100  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)

_EXCLUSIVE = 1 << 31  #171 (line in Coconut source)


def isControl(streamId: StreamId) -> bool:  #174 (line in Coconut source)
    """
    isControl :: StreamId -> Bool
    -- whether it's 0, the connection
    """  #178 (line in Coconut source)
    return streamId == 0  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isControl)  #174 (line in Coconut source)


def isClientInitiated(streamId: StreamId) -> bool:  #182 (line in Coconut source)
    """
    isClientInitiated :: StreamId -> Bool
    """  #185 (line in Coconut source)
    return streamId & 1 == 1  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isClientInitiated)  #182 (line in Coconut source)


def isServerInitiated(streamId: StreamId) -> bool:  #189 (line in Coconut source)
    """
    isServerInitiated :: StreamId -> Bool
    """  #192 (line in Coconut source)
    return streamId != 0 and streamId & 1 == 0  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isServerInitiated)  #189 (line in Coconut source)


def testExclusive(streamId: StreamId) -> bool:  #196 (line in Coconut source)
    """
    testExclusive :: StreamId -> Bool
    """  #199 (line in Coconut source)
    return streamId & _EXCLUSIVE != 0  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testExclusive)  #196 (line in Coconut source)


def setExclusive(streamId: StreamId) -> StreamId:  #203 (line in Coconut source)
    """
    setExclusive :: StreamId -> StreamId
    """  #206 (line in Coconut source)
    return streamId | _EXCLUSIVE  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setExclusive)  #203 (line in Coconut source)


def clearExclusive(streamId: StreamId) -> StreamId:  #210 (line in Coconut source)
    """
    clearExclusive :: StreamId -> StreamId
    """  #213 (line in Coconut source)
    return streamId & ~_EXCLUSIVE  #214 (line in Coconut source)


#: type Weight = Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearExclusive)  #210 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    Weight = _coconut.TypeAliasType("Weight", 'int')  # type: _coconut.typing.TypeAlias  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    Weight = _coconut_type_alias('Weight', 'int', _coconut.globals())  #218 (line in Coconut source)



class Priority(_coconut.NamedTuple("Priority", [("exclusive", 'bool'), ("streamDependency", 'StreamId'), ("weight", 'Weight')])):  #221 (line in Coconut source)
    """
    data Priority = Priority {exclusive :: Bool, streamDependency :: StreamId, weight :: Weight}
    """  #224 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('exclusive', 'streamDependency', 'weight')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        exclusive: bool  #221 (line in Coconut source)
        streamDependency: StreamId  #221 (line in Coconut source)
        weight: Weight  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exclusive, streamDependency, weight,) = _coconut.data_field_getters(3)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    __record_syntax__ = True  #225 (line in Coconut source)


    # Flags:

    #: type FrameFlags = Word8
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exclusive', 'streamDependency', 'weight'))  #225 (line in Coconut source)

if TYPE_CHECKING:  #231 (line in Coconut source)
    FrameFlags = _coconut.TypeAliasType("FrameFlags", 'int')  # type: _coconut.typing.TypeAlias  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    FrameFlags = _coconut_type_alias('FrameFlags', 'int', _coconut.globals())  #231 (line in Coconut source)

#: defaultFlags :: FrameFlags
defaultFlags: FrameFlags = 0  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


def testEndStream(flags: FrameFlags) -> bool:  #236 (line in Coconut source)
    """
    testEndStream :: FrameFlags -> Bool
    """  #239 (line in Coconut source)
    return flags & 1 != 0  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testEndStream)  #236 (line in Coconut source)


def testAck(flags: FrameFlags) -> bool:  #243 (line in Coconut source)
    """
    testAck :: FrameFlags -> Bool
    """  #246 (line in Coconut source)
    return flags & 1 != 0  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testAck)  #243 (line in Coconut source)


def testEndHeader(flags: FrameFlags) -> bool:  #250 (line in Coconut source)
    """
    testEndHeader :: FrameFlags -> Bool
    """  #253 (line in Coconut source)
    return flags & 4 != 0  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testEndHeader)  #250 (line in Coconut source)


def testPadded(flags: FrameFlags) -> bool:  #257 (line in Coconut source)
    """
    testPadded :: FrameFlags -> Bool
    """  #260 (line in Coconut source)
    return flags & 8 != 0  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPadded)  #257 (line in Coconut source)


def testPriority(flags: FrameFlags) -> bool:  #264 (line in Coconut source)
    """
    testPriority :: FrameFlags -> Bool
    """  #267 (line in Coconut source)
    return flags & 32 != 0  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testPriority)  #264 (line in Coconut source)


def setEndStream(flags: FrameFlags) -> FrameFlags:  #271 (line in Coconut source)
    """
    setEndStream :: FrameFlags -> FrameFlags
    """  #274 (line in Coconut source)
    return flags | 1  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEndStream)  #271 (line in Coconut source)


def setAck(flags: FrameFlags) -> FrameFlags:  #278 (line in Coconut source)
    """
    setAck :: FrameFlags -> FrameFlags
    """  #281 (line in Coconut source)
    return flags | 1  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setAck)  #278 (line in Coconut source)


def setEndHeader(flags: FrameFlags) -> FrameFlags:  #285 (line in Coconut source)
    """
    setEndHeader :: FrameFlags -> FrameFlags
    """  #288 (line in Coconut source)
    return flags | 4  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEndHeader)  #285 (line in Coconut source)


def setPadded(flags: FrameFlags) -> FrameFlags:  #292 (line in Coconut source)
    """
    setPadded :: FrameFlags -> FrameFlags
    """  #295 (line in Coconut source)
    return flags | 8  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPadded)  #292 (line in Coconut source)


def setPriority(flags: FrameFlags) -> FrameFlags:  #299 (line in Coconut source)
    """
    setPriority :: FrameFlags -> FrameFlags
    """  #302 (line in Coconut source)
    return flags | 32  #303 (line in Coconut source)


# Frames:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPriority)  #299 (line in Coconut source)


@deriving(Ord)  #309 (line in Coconut source)
class FrameType(_coconut.NamedTuple("FrameType", [("number", 'int')])):  #310 (line in Coconut source)
    """
    newtype FrameType = FrameType Word8
    """  #313 (line in Coconut source)

    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('number',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        number: int  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)

    @_coconut_tco  #315 (line in Coconut source)
    def __show__(self) -> str:  #315 (line in Coconut source)
        return _coconut_tail_call_of(_shown)("FrameType", _FRAMES, self.number)  #315 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #315 (line in Coconut source)

_FRAMES = (  #318 (line in Coconut source)
    "FrameData",  #319 (line in Coconut source)
    "FrameHeaders",  #320 (line in Coconut source)
    "FramePriority",  #321 (line in Coconut source)
    "FrameRSTStream",  #322 (line in Coconut source)
    "FrameSettings",  #323 (line in Coconut source)
    "FramePushPromise",  #324 (line in Coconut source)
    "FramePing",  #325 (line in Coconut source)
    "FrameGoAway",  #326 (line in Coconut source)
    "FrameWindowUpdate",  #327 (line in Coconut source)
    "FrameContinuation")  #328 (line in Coconut source)
FrameData: FrameType = FrameType(0)  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)
FrameHeaders: FrameType = FrameType(1)  #331 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #331 (line in Coconut source)
FramePriority: FrameType = FrameType(2)  #332 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #332 (line in Coconut source)
FrameRSTStream: FrameType = FrameType(3)  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)
FrameSettings: FrameType = FrameType(4)  #334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #334 (line in Coconut source)
FramePushPromise: FrameType = FrameType(5)  #335 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #335 (line in Coconut source)
FramePing: FrameType = FrameType(6)  #336 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #336 (line in Coconut source)
FrameGoAway: FrameType = FrameType(7)  #337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #337 (line in Coconut source)
FrameWindowUpdate: FrameType = FrameType(8)  #338 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)
FrameContinuation: FrameType = FrameType(9)  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)
#: minFrameType :: FrameType
minFrameType: FrameType = FrameData  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)
#: maxFrameType :: FrameType
maxFrameType: FrameType = FrameContinuation  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #343 (line in Coconut source)


def fromFrameType(kind: FrameType) -> int:  #346 (line in Coconut source)
    """
    fromFrameType :: FrameType -> Word8
    """  #349 (line in Coconut source)
    return kind.number  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFrameType)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def toFrameType(number: int) -> FrameType:  #353 (line in Coconut source)
    """
    toFrameType :: Word8 -> FrameType
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(FrameType)(number)  #357 (line in Coconut source)


#: frameHeaderLength :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFrameType)  #353 (line in Coconut source)


frameHeaderLength: int = 9  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)
#: maxPayloadLength :: Int
maxPayloadLength: int = 2**24 - 1  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)
#: defaultPayloadLength :: Int
defaultPayloadLength: int = 2**14  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)
#: connectionPreface :: ByteString
connectionPreface: bytes = b"PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n"  #367 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #367 (line in Coconut source)
#: connectionPrefaceLength :: Int
connectionPrefaceLength: int = len(connectionPreface)  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


class FrameHeader(_coconut.NamedTuple("FrameHeader", [("payloadLength", 'int'), ("flags", 'FrameFlags'), ("streamId", 'StreamId')])):  #372 (line in Coconut source)
    """
    data FrameHeader = FrameHeader {
        payloadLength :: Int, flags :: FrameFlags, streamId :: StreamId
    }
    """  #377 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('payloadLength', 'flags', 'streamId')  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        payloadLength: int  #372 (line in Coconut source)
        flags: FrameFlags  #372 (line in Coconut source)
        streamId: StreamId  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payloadLength, flags, streamId,) = _coconut.data_field_getters(3)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    __record_syntax__ = True  #378 (line in Coconut source)


    #: type HeaderBlockFragment = ByteString
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payloadLength', 'flags', 'streamId'))  #378 (line in Coconut source)

if TYPE_CHECKING:  #382 (line in Coconut source)
    HeaderBlockFragment = _coconut.TypeAliasType("HeaderBlockFragment", 'bytes')  # type: _coconut.typing.TypeAlias  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    HeaderBlockFragment = _coconut_type_alias('HeaderBlockFragment', 'bytes', _coconut.globals())  #382 (line in Coconut source)

#: type Padding = ByteString
if TYPE_CHECKING:  #384 (line in Coconut source)
    Padding = _coconut.TypeAliasType("Padding", 'bytes')  # type: _coconut.typing.TypeAlias  #384 (line in Coconut source)
else:  #384 (line in Coconut source)
    Padding = _coconut_type_alias('Padding', 'bytes', _coconut.globals())  #384 (line in Coconut source)



class _coconut_union_FramePayload(_coconut.union_base):  #387 (line in Coconut source)
    """
    data FramePayload = DataFrame ByteString
                      | HeadersFrame (Maybe Priority) HeaderBlockFragment
                      | PriorityFrame Priority
                      | RSTStreamFrame ErrorCode
                      | SettingsFrame SettingsList
                      | PushPromiseFrame StreamId HeaderBlockFragment
                      | PingFrame ByteString
                      | GoAwayFrame StreamId ErrorCode ByteString
                      | WindowUpdateFrame WindowSize
                      | ContinuationFrame HeaderBlockFragment
                      | UnknownFrame FrameType ByteString
    """  #400 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    if TYPE_CHECKING:  #387 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DataFrame], _coconut.typing.Type[HeadersFrame], _coconut.typing.Type[PriorityFrame], _coconut.typing.Type[RSTStreamFrame], _coconut.typing.Type[SettingsFrame], _coconut.typing.Type[PushPromiseFrame], _coconut.typing.Type[PingFrame], _coconut.typing.Type[GoAwayFrame], _coconut.typing.Type[WindowUpdateFrame], _coconut.typing.Type[ContinuationFrame], _coconut.typing.Type[UnknownFrame]], ...]]'  #387 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FramePayload]]'  #387 (line in Coconut source)
    else:  #387 (line in Coconut source)
        _coconut_union_variants = ('DataFrame', 'HeadersFrame', 'PriorityFrame', 'RSTStreamFrame', 'SettingsFrame', 'PushPromiseFrame', 'PingFrame', 'GoAwayFrame', 'WindowUpdateFrame', 'ContinuationFrame', 'UnknownFrame')  #387 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FramePayload = _coconut.class_named(_coconut_py_str('FramePayload'))(_coconut_union_FramePayload)  #387 (line in Coconut source)
class DataFrame(_coconut_union_FramePayload, _coconut.NamedTuple("DataFrame", [("body", 'bytes')]), _coconut.union_variant):  #401 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    _coconut_is_data = True  #401 (line in Coconut source)
    __match_args__ = ('body',)  #401 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #401 (line in Coconut source)
    def __eq__(self, other):  #401 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #401 (line in Coconut source)
    def __hash__(self):  #401 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #401 (line in Coconut source)
    if not TYPE_CHECKING:  #401 (line in Coconut source)
        body: bytes  #401 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #401 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #401 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #401 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #401 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #401 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #401 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #401 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #401 (line in Coconut source)
class HeadersFrame(_coconut_union_FramePayload, _coconut.NamedTuple("HeadersFrame", [("priority", 'Maybe[Priority]'), ("fragment", 'HeaderBlockFragment')]), _coconut.union_variant):  #402 (line in Coconut source)
    __slots__ = ()  #402 (line in Coconut source)
    _coconut_is_data = True  #402 (line in Coconut source)
    __match_args__ = ('priority', 'fragment')  #402 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #402 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #402 (line in Coconut source)
    def __eq__(self, other):  #402 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #402 (line in Coconut source)
    def __hash__(self):  #402 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #402 (line in Coconut source)
    if not TYPE_CHECKING:  #402 (line in Coconut source)
        priority: Maybe[Priority]  #402 (line in Coconut source)
        fragment: HeaderBlockFragment  #402 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #402 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #402 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #402 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #402 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #402 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priority, fragment,) = _coconut.data_field_getters(2)  #402 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #402 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priority', 'fragment'))  #402 (line in Coconut source)
class PriorityFrame(_coconut_union_FramePayload, _coconut.NamedTuple("PriorityFrame", [("priority", 'Priority')]), _coconut.union_variant):  #403 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ('priority',)  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        priority: Priority  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (priority,) = _coconut.data_field_getters(1)  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('priority',))  #403 (line in Coconut source)
class RSTStreamFrame(_coconut_union_FramePayload, _coconut.NamedTuple("RSTStreamFrame", [("error", 'ErrorCode')]), _coconut.union_variant):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('error',)  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        error: ErrorCode  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #404 (line in Coconut source)
class SettingsFrame(_coconut_union_FramePayload, _coconut.NamedTuple("SettingsFrame", [("settings", 'SettingsList')]), _coconut.union_variant):  #405 (line in Coconut source)
    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ('settings',)  #405 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        settings: SettingsList  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (settings,) = _coconut.data_field_getters(1)  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('settings',))  #405 (line in Coconut source)
class PushPromiseFrame(_coconut_union_FramePayload, _coconut.NamedTuple("PushPromiseFrame", [("promised", 'StreamId'), ("fragment", 'HeaderBlockFragment')]), _coconut.union_variant):  #406 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ('promised', 'fragment')  #406 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        promised: StreamId  #406 (line in Coconut source)
        fragment: HeaderBlockFragment  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (promised, fragment,) = _coconut.data_field_getters(2)  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('promised', 'fragment'))  #406 (line in Coconut source)
class PingFrame(_coconut_union_FramePayload, _coconut.NamedTuple("PingFrame", [("opaque", 'bytes')]), _coconut.union_variant):  #407 (line in Coconut source)
    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ('opaque',)  #407 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        opaque: bytes  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #407 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #407 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opaque,) = _coconut.data_field_getters(1)  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opaque',))  #407 (line in Coconut source)
class GoAwayFrame(_coconut_union_FramePayload, _coconut.NamedTuple("GoAwayFrame", [("last", 'StreamId'), ("error", 'ErrorCode'), ("debug", 'bytes')]), _coconut.union_variant):  #408 (line in Coconut source)
    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('last', 'error', 'debug')  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        last: StreamId  #408 (line in Coconut source)
        error: ErrorCode  #408 (line in Coconut source)
        debug: bytes  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (last, error, debug,) = _coconut.data_field_getters(3)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('last', 'error', 'debug'))  #408 (line in Coconut source)
class WindowUpdateFrame(_coconut_union_FramePayload, _coconut.NamedTuple("WindowUpdateFrame", [("window", 'WindowSize')]), _coconut.union_variant):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('window',)  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        window: WindowSize  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (window,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('window',))  #409 (line in Coconut source)
class ContinuationFrame(_coconut_union_FramePayload, _coconut.NamedTuple("ContinuationFrame", [("fragment", 'HeaderBlockFragment')]), _coconut.union_variant):  #410 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('fragment',)  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        fragment: HeaderBlockFragment  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragment,) = _coconut.data_field_getters(1)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragment',))  #410 (line in Coconut source)
class UnknownFrame(_coconut_union_FramePayload, _coconut.NamedTuple("UnknownFrame", [("kind", 'FrameType'), ("body", 'bytes')]), _coconut.union_variant):  #411 (line in Coconut source)
    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ('kind', 'body')  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        kind: FrameType  #411 (line in Coconut source)
        body: bytes  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, body,) = _coconut.data_field_getters(2)  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'body'))  #411 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    FramePayload: _coconut.typing.TypeAlias = DataFrame | HeadersFrame | PriorityFrame | RSTStreamFrame | SettingsFrame | PushPromiseFrame | PingFrame | GoAwayFrame | WindowUpdateFrame | ContinuationFrame | UnknownFrame  #387 (line in Coconut source)
else:  #387 (line in Coconut source)
    _coconut_union_FramePayload.__union_variants__ = (DataFrame, HeadersFrame, PriorityFrame, RSTStreamFrame, SettingsFrame, PushPromiseFrame, PingFrame, GoAwayFrame, WindowUpdateFrame, ContinuationFrame, UnknownFrame)  #387 (line in Coconut source)
    _coconut_union_FramePayload.__union__ = _coconut_union_FramePayload  #387 (line in Coconut source)
    FramePayload = _coconut_union_FramePayload  #387 (line in Coconut source)

class Frame(_coconut.NamedTuple("Frame", [("frameHeader", 'FrameHeader'), ("framePayload", 'FramePayload')])):  #414 (line in Coconut source)
    """
    data Frame = Frame {frameHeader :: FrameHeader, framePayload :: FramePayload}
    """  #417 (line in Coconut source)
    __slots__ = ()  #414 (line in Coconut source)
    _coconut_is_data = True  #414 (line in Coconut source)
    __match_args__ = ('frameHeader', 'framePayload')  #414 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #414 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #414 (line in Coconut source)
    def __eq__(self, other):  #414 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #414 (line in Coconut source)
    def __hash__(self):  #414 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #414 (line in Coconut source)
    if not TYPE_CHECKING:  #414 (line in Coconut source)
        frameHeader: FrameHeader  #414 (line in Coconut source)
        framePayload: FramePayload  #414 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #414 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #414 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #414 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #414 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #414 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frameHeader, framePayload,) = _coconut.data_field_getters(2)  #414 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #414 (line in Coconut source)
    __record_syntax__ = True  #418 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frameHeader', 'framePayload'))  #418 (line in Coconut source)

_FRAME_TYPES = {  #421 (line in Coconut source)
    DataFrame: FrameData,  #422 (line in Coconut source)
    HeadersFrame: FrameHeaders,  #423 (line in Coconut source)
    PriorityFrame: FramePriority,  #424 (line in Coconut source)
    RSTStreamFrame: FrameRSTStream,  #425 (line in Coconut source)
    SettingsFrame: FrameSettings,  #426 (line in Coconut source)
    PushPromiseFrame: FramePushPromise,  #427 (line in Coconut source)
    PingFrame: FramePing,  #428 (line in Coconut source)
    GoAwayFrame: FrameGoAway,  #429 (line in Coconut source)
    WindowUpdateFrame: FrameWindowUpdate,  #430 (line in Coconut source)
    ContinuationFrame: FrameContinuation}  #431 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    def framePayloadToFrameType(payload: FramePayload) -> FrameType:  #435 (line in Coconut source)
        """
    framePayloadToFrameType :: FramePayload -> FrameType
    """  #435 (line in Coconut source)

        if _coconut.isinstance(payload, UnknownFrame):  #440 (line in Coconut source)
            kind = payload.kind  #440 (line in Coconut source)
            return kind  #440 (line in Coconut source)
        return _FRAME_TYPES[type(payload)]  #441 (line in Coconut source)


else:  #435 (line in Coconut source)
    @_coconut_match_params('0 payload', {"payload": 'FramePayload', "return": 'FrameType'})  #435 (line in Coconut source)
    def framePayloadToFrameType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)
        """
    framePayloadToFrameType :: FramePayload -> FrameType
    """  #435 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        if not _coconut_match_check_0:  #440 (line in Coconut source)
            if _coconut_match_args_len == 1:  #440 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnknownFrame):  #440 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is UnknownFrame and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, UnknownFrame, 'UnknownFrame', 2)  #440 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #440 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_1[0]  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_0 = True  #440 (line in Coconut source)
            if _coconut_match_check_0:  #440 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #440 (line in Coconut source)

                return kind  #440 (line in Coconut source)

        if not _coconut_match_check_0:  #441 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("payload" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("payload")  #441 (line in Coconut source)
                _coconut_match_set_name_payload = _coconut_match_temp_2  #441 (line in Coconut source)
                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                    _coconut_match_check_0 = True  #441 (line in Coconut source)
            if _coconut_match_check_0:  #441 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #441 (line in Coconut source)

                return _FRAME_TYPES[type(payload)]  #441 (line in Coconut source)



        if _coconut_match_check_0 is False:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def framePayloadToFrameType', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)




if TYPE_CHECKING:  #444 (line in Coconut source)
    def isPaddingDefined(payload: FramePayload) -> bool:  #444 (line in Coconut source)
        """
    isPaddingDefined :: FramePayload -> Bool
    """  #444 (line in Coconut source)

        if _coconut.bool():  #449 (line in Coconut source)
            _coconut_case_payload_0 = _coconut_sentinel  #449 (line in Coconut source)
            return True  #449 (line in Coconut source)
        return False  #450 (line in Coconut source)


# Encoding:


else:  #444 (line in Coconut source)
    @_coconut_match_params('0 payload', {"payload": 'FramePayload', "return": 'bool'})  #444 (line in Coconut source)
    def isPaddingDefined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
        """
    isPaddingDefined :: FramePayload -> Bool
    """  #444 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #444 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #444 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #444 (line in Coconut source)
        if not _coconut_match_check_1:  #449 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #449 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("payload" in _coconut_match_kwargs)):  #449 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("payload")  #449 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, (DataFrame, HeadersFrame, PushPromiseFrame)):  #449 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_3  #449 (line in Coconut source)
                    if not _coconut_match_kwargs:  #449 (line in Coconut source)
                        _coconut_match_check_1 = True  #449 (line in Coconut source)
            if _coconut_match_check_1:  #449 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #449 (line in Coconut source)

                return True  #449 (line in Coconut source)

        if not _coconut_match_check_1:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 1:  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_1 = True  #450 (line in Coconut source)
            if _coconut_match_check_1:  #450 (line in Coconut source)

                return False  #450 (line in Coconut source)






        if _coconut_match_check_1 is False:  #444 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPaddingDefined', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)




class EncodeInfo(_coconut.NamedTuple("EncodeInfo", [("encodeFlags", 'FrameFlags'), ("encodeStreamId", 'StreamId'), ("encodePadding", 'Maybe[Padding]')])):  #456 (line in Coconut source)
    """
    data EncodeInfo = EncodeInfo {
        encodeFlags :: FrameFlags, encodeStreamId :: StreamId, encodePadding :: Maybe Padding
    }
    """  #465 (line in Coconut source)
    __slots__ = ()  #456 (line in Coconut source)
    _coconut_is_data = True  #456 (line in Coconut source)
    __match_args__ = ('encodeFlags', 'encodeStreamId', 'encodePadding')  #456 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #456 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #456 (line in Coconut source)
    def __eq__(self, other):  #456 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #456 (line in Coconut source)
    def __hash__(self):  #456 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #456 (line in Coconut source)
    if not TYPE_CHECKING:  #456 (line in Coconut source)
        encodeFlags: FrameFlags  #456 (line in Coconut source)
        encodeStreamId: StreamId  #456 (line in Coconut source)
        encodePadding: Maybe[Padding]  #456 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #456 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #456 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #456 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #456 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #456 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encodeFlags, encodeStreamId, encodePadding,) = _coconut.data_field_getters(3)  #456 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #456 (line in Coconut source)
    __record_syntax__ = True  #466 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encodeFlags', 'encodeStreamId', 'encodePadding'))  #466 (line in Coconut source)

def encodeInfo(setFlags: _coconut.typing.Callable[[FrameFlags], FrameFlags], streamId: StreamId) -> EncodeInfo:  #469 (line in Coconut source)
    """
    encodeInfo :: (FrameFlags -> FrameFlags) -> Int -> EncodeInfo
    """  #472 (line in Coconut source)
    return EncodeInfo(setFlags(defaultFlags), streamId, nothing)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeInfo)  #469 (line in Coconut source)


def encodeFrame(info: EncodeInfo, payload: FramePayload) -> bytes:  #476 (line in Coconut source)
    """
    encodeFrame :: EncodeInfo -> FramePayload -> ByteString
    """  #479 (line in Coconut source)
    return b"".join(encodeFrameChunks(info, payload))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFrame)  #476 (line in Coconut source)


def encodeFrameChunks(info: EncodeInfo, payload: FramePayload) -> _coconut.typing.Sequence[bytes]:  #483 (line in Coconut source)
    """
    encodeFrameChunks :: EncodeInfo -> FramePayload -> [ByteString]
    """  #486 (line in Coconut source)
    _coconut_where_header_0, _coconut_where_chunks_0 = encodeFramePayload(info, payload)  #488 (line in Coconut source)


    return [encodeFrameHeader(framePayloadToFrameType(payload), _coconut_where_header_0), *_coconut_where_chunks_0]  #487 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFrameChunks)  #483 (line in Coconut source)


_HEADER = _struct.Struct(">BHBBI")  #491 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def encodeFrameHeader(kind: FrameType, header: FrameHeader) -> bytes:  #494 (line in Coconut source)
    """
    encodeFrameHeader :: FrameType -> FrameHeader -> ByteString
    """  #497 (line in Coconut source)
    _coconut_where_size_0, _coconut_where_flags_0, _coconut_where_streamId_0 = header  #499 (line in Coconut source)


    return _coconut_tail_call_of(_HEADER.pack)(_coconut_where_size_0 >> 16, _coconut_where_size_0 & 0xFFFF, kind.number, _coconut_where_flags_0, _coconut_where_streamId_0)  #498 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFrameHeader)  #494 (line in Coconut source)


def encodeFramePayload(  #502 (line in Coconut source)
    info: EncodeInfo,  #503 (line in Coconut source)
    payload: FramePayload) -> (  #504 (line in Coconut source)
    _coconut.typing.Tuple[FrameHeader, _coconut.typing.Sequence[bytes]]):  #505 (line in Coconut source)
    """
    encodeFramePayload :: EncodeInfo -> FramePayload -> (FrameHeader, [ByteString])
    """  #508 (line in Coconut source)
    _coconut_where_flags_1, _coconut_where_chunks_1 = _padded(  #510 (line in Coconut source)
        info.encodePadding if isPaddingDefined(payload) else nothing,  #511 (line in Coconut source)
        info.encodeFlags | (32 if _has_priority(payload) else 0),  #512 (line in Coconut source)
        _chunks_of(payload))  #513 (line in Coconut source)


    return (FrameHeader(sum(_coconut.map(len, _coconut_where_chunks_1)), _coconut_where_flags_1, info.encodeStreamId), _coconut_where_chunks_1)  #509 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFramePayload)  #502 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    def _has_priority(payload: FramePayload) -> bool:  #517 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
        if _coconut.isinstance(payload, HeadersFrame) and _coconut.isinstance(payload.priority, Just) and _coconut.bool():  #519 (line in Coconut source)
            return True  #519 (line in Coconut source)
        return False  #520 (line in Coconut source)


else:  #517 (line in Coconut source)
    @_coconut_match_params('1 payload', {"payload": 'FramePayload', "return": 'bool'})  #517 (line in Coconut source)
    def _has_priority(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #517 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
        if not _coconut_match_check_2:  #519 (line in Coconut source)
            if _coconut_match_args_len == 1:  #519 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #519 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, HeadersFrame):  #519 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is HeadersFrame and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, HeadersFrame, 'HeadersFrame', 2)  #519 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #519 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #519 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #519 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #519 (line in Coconut source)
                                if not _coconut_match_kwargs:  #519 (line in Coconut source)
                                    _coconut_match_check_2 = True  #519 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #519 (line in Coconut source)
                                _coconut_match_check_2 = None  #519 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #519 (line in Coconut source)
            if _coconut_match_check_2:  #519 (line in Coconut source)

                return True  #519 (line in Coconut source)

        if not _coconut_match_check_2:  #520 (line in Coconut source)
            if _coconut_match_args_len == 1:  #520 (line in Coconut source)
                if not _coconut_match_kwargs:  #520 (line in Coconut source)
                    _coconut_match_check_2 = True  #520 (line in Coconut source)
            if _coconut_match_check_2:  #520 (line in Coconut source)

                return False  #520 (line in Coconut source)



        if not _coconut_match_check_2:  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_priority', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #517 (line in Coconut source)




if TYPE_CHECKING:  #523 (line in Coconut source)
    def _padded(padding: Maybe[Padding], flags: FrameFlags, chunks: _coconut.typing.Sequence[bytes]) -> (_coconut.typing.Tuple[FrameFlags, _coconut.typing.Sequence[bytes]]):  #523 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #523 (line in Coconut source)
            if _coconut.isinstance(padding, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(padding, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #523 (line in Coconut source)
                pass  #523 (line in Coconut source)
            else:  #523 (line in Coconut source)
                _coconut.match_must_be_total(padding)  #523 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #530 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #529 (line in Coconut source)
        if _coconut.is_instance(padding, _coconut_case_instance_0):  #529 (line in Coconut source)
            return (flags, chunks)  #529 (line in Coconut source)
        if _coconut.isinstance(padding, Just):  #530 (line in Coconut source)
            _coconut_case_padding_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(padding))[0]  #530 (line in Coconut source)
            return ((setPadded(flags), [bytes([len(_coconut_case_padding_0),]), *chunks, _coconut_case_padding_0]))  #531 (line in Coconut source)


        raise _coconut.NotImplementedError  #523 (line in Coconut source)
else:  #523 (line in Coconut source)
    @_coconut_match_params('1 padding, flags, chunks', {"padding": 'Maybe[Padding]', "flags": 'FrameFlags', "chunks": '_coconut.typing.Sequence[bytes]', "return": '(_coconut.typing.Tuple[FrameFlags, _coconut.typing.Sequence[bytes]])'})  #523 (line in Coconut source)
    def _padded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #523 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #523 (line in Coconut source)
        if not _coconut_match_check_3:  #529 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #529 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("chunks" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #529 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("flags")  #529 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunks")  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #529 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_9  #529 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_10  #529 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_3 = True  #529 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #529 (line in Coconut source)
                        _coconut_match_check_3 = None  #529 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #529 (line in Coconut source)
            if _coconut_match_check_3:  #529 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #529 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #529 (line in Coconut source)

                return (flags, chunks)  #529 (line in Coconut source)

        if not _coconut_match_check_3:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #530 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("chunks" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #530 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("flags")  #530 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("chunks")  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #530 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #530 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_13  #530 (line in Coconut source)
                    _coconut_match_set_name_chunks = _coconut_match_temp_14  #530 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #530 (line in Coconut source)
                        _coconut_match_set_name_padding = _coconut_match_temp_15[0]  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_3 = True  #530 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #530 (line in Coconut source)
                        _coconut_match_check_3 = None  #530 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #530 (line in Coconut source)
            if _coconut_match_check_3:  #530 (line in Coconut source)
                padding = _coconut_match_set_name_padding  #530 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #530 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #530 (line in Coconut source)

                return ((setPadded(flags), [bytes([len(padding),]), *chunks, padding]))  #531 (line in Coconut source)



        if not _coconut_match_check_3:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _padded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #523 (line in Coconut source)




@_coconut_tco  #535 (line in Coconut source)
def _word(n: int) -> bytes:  #535 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)(4, "big")  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #535 (line in Coconut source)


if TYPE_CHECKING:  #538 (line in Coconut source)
    def _chunks_of(payload: FramePayload) -> _coconut.typing.Sequence[bytes]:  #538 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #538 (line in Coconut source)
            if _coconut.isinstance(payload, DataFrame) or _coconut.isinstance(payload, PriorityFrame) or _coconut.isinstance(payload, RSTStreamFrame) or _coconut.isinstance(payload, SettingsFrame) or _coconut.isinstance(payload, PushPromiseFrame) or _coconut.isinstance(payload, PingFrame) or _coconut.isinstance(payload, GoAwayFrame) or _coconut.isinstance(payload, WindowUpdateFrame) or _coconut.isinstance(payload, ContinuationFrame) or _coconut.isinstance(payload, UnknownFrame):  #538 (line in Coconut source)
                pass  #538 (line in Coconut source)
            elif _coconut.isinstance(payload, HeadersFrame):  #538 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = payload[0]  #538 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #538 (line in Coconut source)
                    pass  #538 (line in Coconut source)
                else:  #538 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #538 (line in Coconut source)
            else:  #538 (line in Coconut source)
                _coconut.match_must_be_total(payload)  #538 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
        if _coconut.isinstance(payload, DataFrame):  #540 (line in Coconut source)
            _coconut_case_body_0 = payload.body  #540 (line in Coconut source)
            return [_coconut_case_body_0,]  #540 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #541 (line in Coconut source)
        if _coconut.isinstance(payload, HeadersFrame) and _coconut.is_instance(payload.priority, _coconut_case_instance_1) and _coconut.bool():  #541 (line in Coconut source)
            _coconut_case_fragment_0 = payload.fragment  #541 (line in Coconut source)
            return [_coconut_case_fragment_0,]  #541 (line in Coconut source)
        if _coconut.isinstance(payload, HeadersFrame) and _coconut.isinstance(payload.priority, Just) and _coconut.bool():  #542 (line in Coconut source)
            _coconut_case_priority_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(payload.priority))[0]  #542 (line in Coconut source)
            _coconut_case_fragment_1 = payload.fragment  #542 (line in Coconut source)
            return [_priority(_coconut_case_priority_0), _coconut_case_fragment_1]  #542 (line in Coconut source)
        if _coconut.isinstance(payload, PriorityFrame):  #543 (line in Coconut source)
            _coconut_case_priority_1 = payload.priority  #543 (line in Coconut source)
            return [_priority(_coconut_case_priority_1),]  #543 (line in Coconut source)
        if _coconut.isinstance(payload, RSTStreamFrame):  #544 (line in Coconut source)
            _coconut_case_err_0 = payload.error  #544 (line in Coconut source)
            return [_word(_coconut_case_err_0.code),]  #544 (line in Coconut source)
        if _coconut.isinstance(payload, SettingsFrame):  #545 (line in Coconut source)
            settings = payload.settings  #545 (line in Coconut source)
            return ([_struct.pack(">HI", key.key, value) for key, value in settings])  #546 (line in Coconut source)
        if _coconut.isinstance(payload, PushPromiseFrame):  #548 (line in Coconut source)
            promised = payload.promised  #548 (line in Coconut source)
            _coconut_case_fragment_2 = payload.fragment  #548 (line in Coconut source)
            return [_word(promised), _coconut_case_fragment_2]  #548 (line in Coconut source)
        if _coconut.isinstance(payload, PingFrame):  #549 (line in Coconut source)
            opaque = payload.opaque  #549 (line in Coconut source)
            return [opaque,]  #549 (line in Coconut source)
        if _coconut.isinstance(payload, GoAwayFrame):  #550 (line in Coconut source)
            last = payload.last  #550 (line in Coconut source)
            _coconut_case_err_1 = payload.error  #550 (line in Coconut source)
            debug = payload.debug  #550 (line in Coconut source)
            return [_word(last), _word(_coconut_case_err_1.code), debug]  #550 (line in Coconut source)
        if _coconut.isinstance(payload, WindowUpdateFrame):  #551 (line in Coconut source)
            window = payload.window  #551 (line in Coconut source)
            return [_word(window),]  #551 (line in Coconut source)
        if _coconut.isinstance(payload, ContinuationFrame):  #552 (line in Coconut source)
            _coconut_case_fragment_3 = payload.fragment  #552 (line in Coconut source)
            return [_coconut_case_fragment_3,]  #552 (line in Coconut source)
        if _coconut.isinstance(payload, UnknownFrame):  #553 (line in Coconut source)
            _coconut_case_body_1 = payload.body  #553 (line in Coconut source)
            return [_coconut_case_body_1,]  #553 (line in Coconut source)


        raise _coconut.NotImplementedError  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    @_coconut_match_params('1 payload', {"payload": 'FramePayload', "return": '_coconut.typing.Sequence[bytes]'})  #538 (line in Coconut source)
    def _chunks_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #538 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #538 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #538 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #538 (line in Coconut source)
        if not _coconut_match_check_4:  #540 (line in Coconut source)
            if _coconut_match_args_len == 1:  #540 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DataFrame):  #540 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is DataFrame and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, DataFrame, 'DataFrame', 1)  #540 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #540 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_17[0]  #540 (line in Coconut source)
                        if not _coconut_match_kwargs:  #540 (line in Coconut source)
                            _coconut_match_check_4 = True  #540 (line in Coconut source)
            if _coconut_match_check_4:  #540 (line in Coconut source)
                body = _coconut_match_set_name_body  #540 (line in Coconut source)

                return [body,]  #540 (line in Coconut source)

        if not _coconut_match_check_4:  #541 (line in Coconut source)
            if not TYPE_CHECKING:  #541 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], HeadersFrame)) if _coconut_match_args_len == 1 else False  #541 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #541 (line in Coconut source)
                if _coconut_match_args_len == 1:  #541 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #541 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, HeadersFrame)):  #541 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is HeadersFrame and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, HeadersFrame, 'HeadersFrame', 2)  #541 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #541 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[0]  #541 (line in Coconut source)
                            _coconut_match_set_name_fragment = _coconut_match_temp_19[1]  #541 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #541 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #541 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #541 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #541 (line in Coconut source)
                                        _coconut_match_check_4 = True  #541 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #541 (line in Coconut source)
                                    _coconut_match_check_4 = None  #541 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_20, Nothing, 'Nothing', 0, ())  #541 (line in Coconut source)
                if _coconut_match_check_4:  #541 (line in Coconut source)
                    fragment = _coconut_match_set_name_fragment  #541 (line in Coconut source)

                    return [fragment,]  #541 (line in Coconut source)

        if not _coconut_match_check_4:  #542 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #542 (line in Coconut source)
                if _coconut_match_args_len == 1:  #542 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #542 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, HeadersFrame)):  #542 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is HeadersFrame and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, HeadersFrame, 'HeadersFrame', 2)  #542 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #542 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #542 (line in Coconut source)
                            _coconut_match_set_name_fragment = _coconut_match_temp_23[1]  #542 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #542 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #542 (line in Coconut source)
                                    _coconut_match_set_name_priority = _coconut_match_temp_25[0]  #542 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                        _coconut_match_check_4 = True  #542 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #542 (line in Coconut source)
                                    _coconut_match_check_4 = None  #542 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #542 (line in Coconut source)
                if _coconut_match_check_4:  #542 (line in Coconut source)
                    priority = _coconut_match_set_name_priority  #542 (line in Coconut source)
                    fragment = _coconut_match_set_name_fragment  #542 (line in Coconut source)

                    return [_priority(priority), fragment]  #542 (line in Coconut source)

        if not _coconut_match_check_4:  #543 (line in Coconut source)
            if _coconut_match_args_len == 1:  #543 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #543 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, PriorityFrame):  #543 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is PriorityFrame and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, PriorityFrame, 'PriorityFrame', 1)  #543 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #543 (line in Coconut source)
                        _coconut_match_set_name_priority = _coconut_match_temp_27[0]  #543 (line in Coconut source)
                        if not _coconut_match_kwargs:  #543 (line in Coconut source)
                            _coconut_match_check_4 = True  #543 (line in Coconut source)
            if _coconut_match_check_4:  #543 (line in Coconut source)
                priority = _coconut_match_set_name_priority  #543 (line in Coconut source)

                return [_priority(priority),]  #543 (line in Coconut source)

        if not _coconut_match_check_4:  #544 (line in Coconut source)
            if _coconut_match_args_len == 1:  #544 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #544 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, RSTStreamFrame):  #544 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is RSTStreamFrame and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, RSTStreamFrame, 'RSTStreamFrame', 1)  #544 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #544 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_29[0]  #544 (line in Coconut source)
                        if not _coconut_match_kwargs:  #544 (line in Coconut source)
                            _coconut_match_check_4 = True  #544 (line in Coconut source)
            if _coconut_match_check_4:  #544 (line in Coconut source)
                err = _coconut_match_set_name_err  #544 (line in Coconut source)

                return [_word(err.code),]  #544 (line in Coconut source)

        if not _coconut_match_check_4:  #545 (line in Coconut source)
            if _coconut_match_args_len == 1:  #545 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SettingsFrame):  #545 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is SettingsFrame and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, SettingsFrame, 'SettingsFrame', 1)  #545 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #545 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_31[0]  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_4 = True  #545 (line in Coconut source)
            if _coconut_match_check_4:  #545 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #545 (line in Coconut source)

                return ([_struct.pack(">HI", key.key, value) for key, value in settings])  #546 (line in Coconut source)

        if not _coconut_match_check_4:  #548 (line in Coconut source)
            if _coconut_match_args_len == 1:  #548 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PushPromiseFrame):  #548 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is PushPromiseFrame and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, PushPromiseFrame, 'PushPromiseFrame', 2)  #548 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #548 (line in Coconut source)
                        _coconut_match_set_name_promised = _coconut_match_temp_33[0]  #548 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_33[1]  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_4 = True  #548 (line in Coconut source)
            if _coconut_match_check_4:  #548 (line in Coconut source)
                promised = _coconut_match_set_name_promised  #548 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #548 (line in Coconut source)

                return [_word(promised), fragment]  #548 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            if _coconut_match_args_len == 1:  #549 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #549 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, PingFrame):  #549 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is PingFrame and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, PingFrame, 'PingFrame', 1)  #549 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #549 (line in Coconut source)
                        _coconut_match_set_name_opaque = _coconut_match_temp_35[0]  #549 (line in Coconut source)
                        if not _coconut_match_kwargs:  #549 (line in Coconut source)
                            _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                opaque = _coconut_match_set_name_opaque  #549 (line in Coconut source)

                return [opaque,]  #549 (line in Coconut source)

        if not _coconut_match_check_4:  #550 (line in Coconut source)
            if _coconut_match_args_len == 1:  #550 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, GoAwayFrame):  #550 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is GoAwayFrame and _coconut.len(_coconut_match_temp_36) == 3 else _coconut_match_data_fields(_coconut_match_temp_36, GoAwayFrame, 'GoAwayFrame', 3)  #550 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #550 (line in Coconut source)
                        _coconut_match_set_name_last = _coconut_match_temp_37[0]  #550 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_37[1]  #550 (line in Coconut source)
                        _coconut_match_set_name_debug = _coconut_match_temp_37[2]  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_4 = True  #550 (line in Coconut source)
            if _coconut_match_check_4:  #550 (line in Coconut source)
                last = _coconut_match_set_name_last  #550 (line in Coconut source)
                err = _coconut_match_set_name_err  #550 (line in Coconut source)
                debug = _coconut_match_set_name_debug  #550 (line in Coconut source)

                return [_word(last), _word(err.code), debug]  #550 (line in Coconut source)

        if not _coconut_match_check_4:  #551 (line in Coconut source)
            if _coconut_match_args_len == 1:  #551 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #551 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, WindowUpdateFrame):  #551 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is WindowUpdateFrame and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, WindowUpdateFrame, 'WindowUpdateFrame', 1)  #551 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #551 (line in Coconut source)
                        _coconut_match_set_name_window = _coconut_match_temp_39[0]  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_4 = True  #551 (line in Coconut source)
            if _coconut_match_check_4:  #551 (line in Coconut source)
                window = _coconut_match_set_name_window  #551 (line in Coconut source)

                return [_word(window),]  #551 (line in Coconut source)

        if not _coconut_match_check_4:  #552 (line in Coconut source)
            if _coconut_match_args_len == 1:  #552 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, ContinuationFrame):  #552 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is ContinuationFrame and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, ContinuationFrame, 'ContinuationFrame', 1)  #552 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_fragment = _coconut_match_temp_41[0]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_4 = True  #552 (line in Coconut source)
            if _coconut_match_check_4:  #552 (line in Coconut source)
                fragment = _coconut_match_set_name_fragment  #552 (line in Coconut source)

                return [fragment,]  #552 (line in Coconut source)

        if not _coconut_match_check_4:  #553 (line in Coconut source)
            if _coconut_match_args_len == 1:  #553 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, UnknownFrame):  #553 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is UnknownFrame and _coconut.len(_coconut_match_temp_42) == 2 else _coconut_match_data_fields(_coconut_match_temp_42, UnknownFrame, 'UnknownFrame', 2)  #553 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #553 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_43[1]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_4 = True  #553 (line in Coconut source)
            if _coconut_match_check_4:  #553 (line in Coconut source)
                body = _coconut_match_set_name_body  #553 (line in Coconut source)

                return [body,]  #553 (line in Coconut source)



        if not _coconut_match_check_4:  #538 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chunks_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #538 (line in Coconut source)




if TYPE_CHECKING:  #556 (line in Coconut source)
    def _priority(priority: Priority) -> bytes:  #556 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #556 (line in Coconut source)
            if _coconut.isinstance(priority, Priority):  #556 (line in Coconut source)
                pass  #556 (line in Coconut source)
            else:  #556 (line in Coconut source)
                _coconut.match_must_be_total(priority)  #556 (line in Coconut source)
        if _coconut.isinstance(priority, Priority):  #558 (line in Coconut source)
            exclusive = priority.exclusive  #558 (line in Coconut source)
            on = priority.streamDependency  #558 (line in Coconut source)
            weight = priority.weight  #558 (line in Coconut source)
            return (_word(setExclusive(on) if exclusive else on) + bytes([weight - 1,]))  #559 (line in Coconut source)


        # Decoding:


        raise _coconut.NotImplementedError  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_match_params('1 priority', {"priority": 'Priority', "return": 'bytes'})  #556 (line in Coconut source)
    def _priority(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        if not _coconut_match_check_5:  #558 (line in Coconut source)
            if _coconut_match_args_len == 1:  #558 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Priority):  #558 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Priority and _coconut.len(_coconut_match_temp_44) == 3 else _coconut_match_data_fields(_coconut_match_temp_44, Priority, 'Priority', 3)  #558 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #558 (line in Coconut source)
                        _coconut_match_set_name_exclusive = _coconut_match_temp_45[0]  #558 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_45[1]  #558 (line in Coconut source)
                        _coconut_match_set_name_weight = _coconut_match_temp_45[2]  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_5 = True  #558 (line in Coconut source)
            if _coconut_match_check_5:  #558 (line in Coconut source)
                exclusive = _coconut_match_set_name_exclusive  #558 (line in Coconut source)
                on = _coconut_match_set_name_on  #558 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #558 (line in Coconut source)

                return (_word(setExclusive(on) if exclusive else on) + bytes([weight - 1,]))  #559 (line in Coconut source)






        if _coconut_match_check_5 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _priority', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #566 (line in Coconut source)

@_coconut_tco  #567 (line in Coconut source)
def _trying(func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[FrameDecodeError, _coconut_typevar_A_0]:  #566 (line in Coconut source)
    try:  #567 (line in Coconut source)
        return Right(func())  #568 (line in Coconut source)
    except FrameDecodeError as err:  #569 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #566 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def decodeFrame(data: bytes) -> Either[FrameDecodeError, Frame]:  #573 (line in Coconut source)
    """
    decodeFrame :: ByteString -> Either FrameDecodeError Frame
    """  #576 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: _whole_frame(data))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFrame)  #573 (line in Coconut source)


def _whole_frame(data: bytes) -> Frame:  #580 (line in Coconut source)
    kind, header = checkedHeader(*decodeFrameHeader(data[:9]))  #581 (line in Coconut source)
    return Frame(header, framePayloadOf(kind, header, data[9:]))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_frame)  #580 (line in Coconut source)


def decodeFrameHeader(data: bytes) -> (_coconut.typing.Tuple[FrameType, FrameHeader]):  #585 (line in Coconut source)
    """
    decodeFrameHeader :: ByteString -> (FrameType, FrameHeader)
    """  #588 (line in Coconut source)
    _coconut_where_high_0, _coconut_where_low_0, _coconut_where_kind_0, _coconut_where_flags_2, _coconut_where_streamId_1 = _HEADER.unpack(data)  #593 (line in Coconut source)


    return (  #589 (line in Coconut source)
        FrameType(_coconut_where_kind_0),  #590 (line in Coconut source)
        FrameHeader(_coconut_where_high_0 << 16 | _coconut_where_low_0, _coconut_where_flags_2, clearExclusive(_coconut_where_streamId_1)))  #591 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFrameHeader)  #585 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def checkFrameHeader(  #596 (line in Coconut source)
    typed: (_coconut.typing.Tuple[FrameType, FrameHeader])  #597 (line in Coconut source)
    ) -> Either[FrameDecodeError, (_coconut.typing.Tuple[FrameType, FrameHeader])]:  #598 (line in Coconut source)
    """
    checkFrameHeader :: (FrameType, FrameHeader) -> Either FrameDecodeError (FrameType, FrameHeader)
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: checkedHeader(*typed))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkFrameHeader)  #596 (line in Coconut source)


def checkedHeader(kind: FrameType, header: FrameHeader) -> (_coconut.typing.Tuple[FrameType, FrameHeader]):  #605 (line in Coconut source)
    """As checkFrameHeader, raising the error."""  #606 (line in Coconut source)
    size, _, streamId = header  #607 (line in Coconut source)
    if streamId == 0 and kind.number in (0, 1, 2, 3, 5, 9):  #608 (line in Coconut source)
        raise FrameDecodeError(ProtocolError, streamId, b"cannot used in control stream")  #609 (line in Coconut source)
    if streamId != 0 and kind.number in (4, 6, 7):  #610 (line in Coconut source)
        raise FrameDecodeError(  #611 (line in Coconut source)
            ProtocolError, streamId, b"cannot used in non-zero stream")  #612 (line in Coconut source)
    if kind == FramePushPromise and isServerInitiated(streamId):  #614 (line in Coconut source)
        raise FrameDecodeError(  #615 (line in Coconut source)
            ProtocolError,  #616 (line in Coconut source)
            streamId,  #617 (line in Coconut source)
            b"push promise must be used with an odd stream identifier")  #618 (line in Coconut source)
    problem = _size_problem(kind.number, testPadded(header.flags), header.flags, size)  #620 (line in Coconut source)
    if problem is not None:  #621 (line in Coconut source)
        raise FrameDecodeError(FrameSizeError, streamId, problem)  #622 (line in Coconut source)
    return (kind, header)  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkedHeader)  #605 (line in Coconut source)


if TYPE_CHECKING:  #626 (line in Coconut source)
    def _size_problem(kind: int, padded: bool, flags: FrameFlags, size: int) -> _coconut.typing.Optional[bytes]:  #626 (line in Coconut source)
        """What's wrong with the length of a frame, from its number and whether it's padded."""  #626 (line in Coconut source)

        _coconut_case_item_0 = kind  #630 (line in Coconut source)
        if _coconut.isinstance(padded, _coconut.bool) and padded is True and size == 0 and _coconut.bool():  #630 (line in Coconut source)
            assert (_coconut_case_item_0 == 0 or _coconut_case_item_0 == 1)  #630 (line in Coconut source)
            return b"insufficient payload for Pad Length"  #630 (line in Coconut source)

        if kind == 1:  #632 (line in Coconut source)
            if testPriority(flags) and size < 5:  #632 (line in Coconut source)
                return (b"insufficient payload for priority fields")  #633 (line in Coconut source)

        if kind == 1 and _coconut.isinstance(padded, _coconut.bool) and padded is True and size == 5:  #636 (line in Coconut source)
            _coconut_case_flags_0 = _coconut_sentinel  #636 (line in Coconut source)
            if testPriority(_coconut_case_flags_0):  #636 (line in Coconut source)
                return (b"insufficient payload for Pad Length and priority fields")  #637 (line in Coconut source)

        if kind == 2:  #640 (line in Coconut source)
            if size != 5:  #640 (line in Coconut source)
                return b"payload length is not 5 in priority frame"  #640 (line in Coconut source)

        if kind == 3:  #642 (line in Coconut source)
            if size != 4:  #642 (line in Coconut source)
                return b"payload length is not 4 in rst stream frame"  #642 (line in Coconut source)

        if kind == 4:  #644 (line in Coconut source)
            if size % 6 != 0:  #644 (line in Coconut source)
                return (b"payload length is not multiple of 6 in settings frame")  #645 (line in Coconut source)

        if kind == 4:  #648 (line in Coconut source)
            if testAck(flags) and size != 0:  #648 (line in Coconut source)
                return (b"payload length must be 0 if ack flag is set")  #649 (line in Coconut source)

        if kind == 5 and _coconut.isinstance(padded, _coconut.bool) and padded is True:  #652 (line in Coconut source)
            if size < 5:  #652 (line in Coconut source)
                return (b"insufficient payload for Pad Length and promised stream id")  #653 (line in Coconut source)

        if kind == 5 and _coconut.isinstance(padded, _coconut.bool) and padded is False:  #656 (line in Coconut source)
            if size < 4:  #656 (line in Coconut source)
                return b"insufficient payload for promised stream id"  #656 (line in Coconut source)

        if kind == 6:  #658 (line in Coconut source)
            if size != 8:  #658 (line in Coconut source)
                return b"payload length is 8 in ping frame"  #658 (line in Coconut source)

        if kind == 7:  #660 (line in Coconut source)
            if size < 8:  #660 (line in Coconut source)
                return b"goaway body must be 8 bytes or larger"  #660 (line in Coconut source)

        if kind == 8:  #662 (line in Coconut source)
            if size != 4:  #662 (line in Coconut source)
                return b"payload length is 4 in window update frame"  #662 (line in Coconut source)

        return None  #664 (line in Coconut source)


else:  #626 (line in Coconut source)
    @_coconut_match_params('1 kind, padded, flags, size', {"kind": 'int', "padded": 'bool', "flags": 'FrameFlags', "size": 'int', "return": '_coconut.typing.Optional[bytes]'})  #626 (line in Coconut source)
    def _size_problem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #626 (line in Coconut source)
        """What's wrong with the length of a frame, from its number and whether it's padded."""  #626 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #626 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #626 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #626 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #626 (line in Coconut source)
        if not _coconut_match_check_6:  #630 (line in Coconut source)
            if _coconut_match_args_len == 4:  #630 (line in Coconut source)
                if (_coconut_match_args[1] is True) and (_coconut_match_args[3] == 0):  #630 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_6 = True  #630 (line in Coconut source)
            if _coconut_match_check_6:  #630 (line in Coconut source)
                _coconut_match_check_6 = False  #630 (line in Coconut source)
                if not _coconut_match_check_6:  #630 (line in Coconut source)
                    if _coconut_match_temp_46 == 0:  #630 (line in Coconut source)
                        _coconut_match_check_6 = True  #630 (line in Coconut source)

                if not _coconut_match_check_6:  #630 (line in Coconut source)
                    if _coconut_match_temp_46 == 1:  #630 (line in Coconut source)
                        _coconut_match_check_6 = True  #630 (line in Coconut source)

            if _coconut_match_check_6:  #630 (line in Coconut source)

                return b"insufficient payload for Pad Length"  #630 (line in Coconut source)


        if not _coconut_match_check_6:  #632 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #632 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("padded" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #632 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #632 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("padded")  #632 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("flags")  #632 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #632 (line in Coconut source)
                    _coconut_match_set_name_padded = _coconut_match_temp_47  #632 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_48  #632 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_49  #632 (line in Coconut source)
                    if not _coconut_match_kwargs:  #632 (line in Coconut source)
                        _coconut_match_check_6 = True  #632 (line in Coconut source)
            if _coconut_match_check_6:  #632 (line in Coconut source)
                padded = _coconut_match_set_name_padded  #632 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #632 (line in Coconut source)
                size = _coconut_match_set_name_size  #632 (line in Coconut source)
                if testPriority(flags) and size < 5:  #632 (line in Coconut source)

                    return (b"insufficient payload for priority fields")  #633 (line in Coconut source)

                else:  #632 (line in Coconut source)
                    _coconut_match_check_6 = False  #632 (line in Coconut source)

        if not _coconut_match_check_6:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #636 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("flags" not in _coconut_match_kwargs):  #636 (line in Coconut source)
                if (_coconut_match_args[0] == 1) and (_coconut_match_args[1] is True) and (_coconut_match_args[3] == 5):  #636 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_args[2]  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_6 = True  #636 (line in Coconut source)
            if _coconut_match_check_6:  #636 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #636 (line in Coconut source)
                if testPriority(flags):  #636 (line in Coconut source)

                    return (b"insufficient payload for Pad Length and priority fields")  #637 (line in Coconut source)

                else:  #636 (line in Coconut source)
                    _coconut_match_check_6 = False  #636 (line in Coconut source)

        if not _coconut_match_check_6:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #640 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #640 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #640 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_50  #640 (line in Coconut source)
                    if not _coconut_match_kwargs:  #640 (line in Coconut source)
                        _coconut_match_check_6 = True  #640 (line in Coconut source)
            if _coconut_match_check_6:  #640 (line in Coconut source)
                size = _coconut_match_set_name_size  #640 (line in Coconut source)
                if size != 5:  #640 (line in Coconut source)

                    return b"payload length is not 5 in priority frame"  #640 (line in Coconut source)

                else:  #640 (line in Coconut source)
                    _coconut_match_check_6 = False  #640 (line in Coconut source)

        if not _coconut_match_check_6:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #642 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #642 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #642 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_51  #642 (line in Coconut source)
                    if not _coconut_match_kwargs:  #642 (line in Coconut source)
                        _coconut_match_check_6 = True  #642 (line in Coconut source)
            if _coconut_match_check_6:  #642 (line in Coconut source)
                size = _coconut_match_set_name_size  #642 (line in Coconut source)
                if size != 4:  #642 (line in Coconut source)

                    return b"payload length is not 4 in rst stream frame"  #642 (line in Coconut source)

                else:  #642 (line in Coconut source)
                    _coconut_match_check_6 = False  #642 (line in Coconut source)

        if not _coconut_match_check_6:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #644 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #644 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_52  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_6 = True  #644 (line in Coconut source)
            if _coconut_match_check_6:  #644 (line in Coconut source)
                size = _coconut_match_set_name_size  #644 (line in Coconut source)
                if size % 6 != 0:  #644 (line in Coconut source)

                    return (b"payload length is not multiple of 6 in settings frame")  #645 (line in Coconut source)

                else:  #644 (line in Coconut source)
                    _coconut_match_check_6 = False  #644 (line in Coconut source)

        if not _coconut_match_check_6:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("flags" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #648 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("flags")  #648 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #648 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_53  #648 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_54  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_6 = True  #648 (line in Coconut source)
            if _coconut_match_check_6:  #648 (line in Coconut source)
                flags = _coconut_match_set_name_flags  #648 (line in Coconut source)
                size = _coconut_match_set_name_size  #648 (line in Coconut source)
                if testAck(flags) and size != 0:  #648 (line in Coconut source)

                    return (b"payload length must be 0 if ack flag is set")  #649 (line in Coconut source)

                else:  #648 (line in Coconut source)
                    _coconut_match_check_6 = False  #648 (line in Coconut source)

        if not _coconut_match_check_6:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #652 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                if (_coconut_match_args[0] == 5) and (_coconut_match_args[1] is True):  #652 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #652 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_55  #652 (line in Coconut source)
                    if not _coconut_match_kwargs:  #652 (line in Coconut source)
                        _coconut_match_check_6 = True  #652 (line in Coconut source)
            if _coconut_match_check_6:  #652 (line in Coconut source)
                size = _coconut_match_set_name_size  #652 (line in Coconut source)
                if size < 5:  #652 (line in Coconut source)

                    return (b"insufficient payload for Pad Length and promised stream id")  #653 (line in Coconut source)

                else:  #652 (line in Coconut source)
                    _coconut_match_check_6 = False  #652 (line in Coconut source)

        if not _coconut_match_check_6:  #656 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #656 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #656 (line in Coconut source)
                if (_coconut_match_args[0] == 5) and (_coconut_match_args[1] is False):  #656 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #656 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_56  #656 (line in Coconut source)
                    if not _coconut_match_kwargs:  #656 (line in Coconut source)
                        _coconut_match_check_6 = True  #656 (line in Coconut source)
            if _coconut_match_check_6:  #656 (line in Coconut source)
                size = _coconut_match_set_name_size  #656 (line in Coconut source)
                if size < 4:  #656 (line in Coconut source)

                    return b"insufficient payload for promised stream id"  #656 (line in Coconut source)

                else:  #656 (line in Coconut source)
                    _coconut_match_check_6 = False  #656 (line in Coconut source)

        if not _coconut_match_check_6:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #658 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #658 (line in Coconut source)
                if _coconut_match_args[0] == 6:  #658 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #658 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_57  #658 (line in Coconut source)
                    if not _coconut_match_kwargs:  #658 (line in Coconut source)
                        _coconut_match_check_6 = True  #658 (line in Coconut source)
            if _coconut_match_check_6:  #658 (line in Coconut source)
                size = _coconut_match_set_name_size  #658 (line in Coconut source)
                if size != 8:  #658 (line in Coconut source)

                    return b"payload length is 8 in ping frame"  #658 (line in Coconut source)

                else:  #658 (line in Coconut source)
                    _coconut_match_check_6 = False  #658 (line in Coconut source)

        if not _coconut_match_check_6:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                if _coconut_match_args[0] == 7:  #660 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #660 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_58  #660 (line in Coconut source)
                    if not _coconut_match_kwargs:  #660 (line in Coconut source)
                        _coconut_match_check_6 = True  #660 (line in Coconut source)
            if _coconut_match_check_6:  #660 (line in Coconut source)
                size = _coconut_match_set_name_size  #660 (line in Coconut source)
                if size < 8:  #660 (line in Coconut source)

                    return b"goaway body must be 8 bytes or larger"  #660 (line in Coconut source)

                else:  #660 (line in Coconut source)
                    _coconut_match_check_6 = False  #660 (line in Coconut source)

        if not _coconut_match_check_6:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #662 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("size" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #662 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("size")  #662 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_59  #662 (line in Coconut source)
                    if not _coconut_match_kwargs:  #662 (line in Coconut source)
                        _coconut_match_check_6 = True  #662 (line in Coconut source)
            if _coconut_match_check_6:  #662 (line in Coconut source)
                size = _coconut_match_set_name_size  #662 (line in Coconut source)
                if size != 4:  #662 (line in Coconut source)

                    return b"payload length is 4 in window update frame"  #662 (line in Coconut source)

                else:  #662 (line in Coconut source)
                    _coconut_match_check_6 = False  #662 (line in Coconut source)

        if not _coconut_match_check_6:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 4:  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_6 = True  #664 (line in Coconut source)
            if _coconut_match_check_6:  #664 (line in Coconut source)

                return None  #664 (line in Coconut source)



        if _coconut_match_check_6 is False:  #626 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_problem', _coconut_match_args, _coconut_match_kwargs)  #626 (line in Coconut source)




@_coconut_tco  #667 (line in Coconut source)
def decodeFramePayload(  #667 (line in Coconut source)
    kind: FrameType,  #668 (line in Coconut source)
    header: FrameHeader,  #669 (line in Coconut source)
    data: bytes  #670 (line in Coconut source)
    ) -> Either[FrameDecodeError, FramePayload]:  #671 (line in Coconut source)
    """
    decodeFramePayload :: FrameType -> FrameHeader -> ByteString -> Either FrameDecodeError FramePayload
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: framePayloadOf(kind, header, data))  #675 (line in Coconut source)


# (how much there has to be, whatever the header says)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFramePayload)  #667 (line in Coconut source)


_SMALLEST = (0, 0, 5, 4, 0, 0, 0, 8, 4, 0)  #679 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def framePayloadOf(kind: FrameType, header: FrameHeader, data: bytes) -> FramePayload:  #682 (line in Coconut source)
    """As decodeFramePayload, raising the error."""  #683 (line in Coconut source)
    size, flags, streamId = header  #684 (line in Coconut source)
    n = kind.number  #685 (line in Coconut source)
    if len(data) < size or (n < 10 and len(data) < _SMALLEST[n]):  #686 (line in Coconut source)
        raise FrameDecodeError(FrameSizeError, streamId, b"payload is too short")  #687 (line in Coconut source)
    body = _unpadded(header, data) if testPadded(flags) and n in (0, 1, 5) else data  #688 (line in Coconut source)
    return _coconut_tail_call_of(_payload)(n, header, body)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(framePayloadOf)  #682 (line in Coconut source)


def _unpadded(header: FrameHeader, data: bytes) -> bytes:  #692 (line in Coconut source)
    if not data:  #693 (line in Coconut source)
        raise FrameDecodeError(  #694 (line in Coconut source)
            FrameSizeError, header.streamId, b"insufficient payload for Pad Length")  #695 (line in Coconut source)
    size = header.payloadLength - data[0] - 1  #697 (line in Coconut source)
    if size < 0:  #698 (line in Coconut source)
        raise FrameDecodeError(ProtocolError, header.streamId, b"padding is not enough")  #699 (line in Coconut source)
    return data[1:1 + size]  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unpadded)  #692 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def _unword(data: bytes) -> int:  #703 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(data[:4], "big")  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unword)  #703 (line in Coconut source)


def _read_priority(data: bytes) -> Priority:  #706 (line in Coconut source)
    _coconut_where_word_0 = _unword(data)  #708 (line in Coconut source)


    return Priority(testExclusive(_coconut_where_word_0), clearExclusive(_coconut_where_word_0), data[4] + 1)  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_priority)  #706 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    def _payload(kind: int, header: FrameHeader, body: bytes) -> FramePayload:  #711 (line in Coconut source)

        if kind == 0:  #713 (line in Coconut source)
            return DataFrame(body)  #713 (line in Coconut source)

        if kind == 1:  #715 (line in Coconut source)
            if not testPriority(header.flags):  #715 (line in Coconut source)
                return HeadersFrame(nothing, body)  #715 (line in Coconut source)

        if kind == 1:  #717 (line in Coconut source)
            if len(body) < 5:  #718 (line in Coconut source)
                raise FrameDecodeError(  #719 (line in Coconut source)
                    FrameSizeError, header.streamId, b"no room for priority fields")  #720 (line in Coconut source)
            return HeadersFrame(Just(_read_priority(body)), body[5:])  #722 (line in Coconut source)

        if kind == 2:  #724 (line in Coconut source)
            return PriorityFrame(_read_priority(body))  #724 (line in Coconut source)

        if kind == 3:  #726 (line in Coconut source)
            return RSTStreamFrame(ErrorCode(_unword(body)))  #726 (line in Coconut source)

        if kind == 4:  #728 (line in Coconut source)
            n = header.payloadLength // 6  #729 (line in Coconut source)
            if n > 10:  #730 (line in Coconut source)
                raise FrameDecodeError(  #731 (line in Coconut source)
                    EnhanceYourCalm, header.streamId, b"Settings is too large")  #732 (line in Coconut source)
            return SettingsFrame([  #734 (line in Coconut source)
                (SettingsKey(key), value)  #735 (line in Coconut source)
                for key, value in _struct.iter_unpack(">HI", body[:6 * n])])  #736 (line in Coconut source)

        if kind == 5:  #739 (line in Coconut source)
            if len(body) < 4:  #740 (line in Coconut source)
                raise FrameDecodeError(  #741 (line in Coconut source)
                    FrameSizeError, header.streamId, b"no room for the promised stream id")  #742 (line in Coconut source)
            promised = clearExclusive(_unword(body))  #744 (line in Coconut source)
            if not isServerInitiated(promised):  #745 (line in Coconut source)
                raise FrameDecodeError(  #746 (line in Coconut source)
                    ProtocolError,  #747 (line in Coconut source)
                    header.streamId,  #748 (line in Coconut source)
                    b"a promised stream must have an even identifier")  #749 (line in Coconut source)
            return PushPromiseFrame(promised, body[4:])  #751 (line in Coconut source)

        if kind == 6:  #753 (line in Coconut source)
            return PingFrame(body)  #753 (line in Coconut source)

        if kind == 7:  #756 (line in Coconut source)
            return (GoAwayFrame(  #756 (line in Coconut source)
                    clearExclusive(_unword(body)), ErrorCode(_unword(body[4:])), body[8:]))  #757 (line in Coconut source)

        if kind == 8:  #761 (line in Coconut source)
            window = clearExclusive(_unword(body))  #762 (line in Coconut source)
            if window == 0:  #763 (line in Coconut source)
                raise FrameDecodeError(  #764 (line in Coconut source)
                    ProtocolError, header.streamId, b"window update must not be 0")  #765 (line in Coconut source)
            return WindowUpdateFrame(window)  #767 (line in Coconut source)

        if kind == 9:  #769 (line in Coconut source)
            return ContinuationFrame(body)  #769 (line in Coconut source)

        return UnknownFrame(FrameType(kind), body)  #771 (line in Coconut source)


else:  #711 (line in Coconut source)
    @_coconut_match_params('0 kind, header, body', {"kind": 'int', "header": 'FrameHeader', "body": 'bytes', "return": 'FramePayload'})  #711 (line in Coconut source)
    def _payload(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #711 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #711 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #711 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #711 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #711 (line in Coconut source)
        if not _coconut_match_check_7:  #713 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #713 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #713 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #713 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #713 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_60  #713 (line in Coconut source)
                    if not _coconut_match_kwargs:  #713 (line in Coconut source)
                        _coconut_match_check_7 = True  #713 (line in Coconut source)
            if _coconut_match_check_7:  #713 (line in Coconut source)
                body = _coconut_match_set_name_body  #713 (line in Coconut source)

                return DataFrame(body)  #713 (line in Coconut source)


        if not _coconut_match_check_7:  #715 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #715 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("header" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #715 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #715 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("header")  #715 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #715 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_61  #715 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_62  #715 (line in Coconut source)
                    if not _coconut_match_kwargs:  #715 (line in Coconut source)
                        _coconut_match_check_7 = True  #715 (line in Coconut source)
            if _coconut_match_check_7:  #715 (line in Coconut source)
                header = _coconut_match_set_name_header  #715 (line in Coconut source)
                body = _coconut_match_set_name_body  #715 (line in Coconut source)
                if not testPriority(header.flags):  #715 (line in Coconut source)

                    return HeadersFrame(nothing, body)  #715 (line in Coconut source)

                else:  #715 (line in Coconut source)
                    _coconut_match_check_7 = False  #715 (line in Coconut source)

        if not _coconut_match_check_7:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #717 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("header" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #717 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #717 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("header")  #717 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #717 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_63  #717 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_64  #717 (line in Coconut source)
                    if not _coconut_match_kwargs:  #717 (line in Coconut source)
                        _coconut_match_check_7 = True  #717 (line in Coconut source)
            if _coconut_match_check_7:  #717 (line in Coconut source)
                header = _coconut_match_set_name_header  #717 (line in Coconut source)
                body = _coconut_match_set_name_body  #717 (line in Coconut source)

                if len(body) < 5:  #718 (line in Coconut source)
                    raise FrameDecodeError(  #719 (line in Coconut source)
                        FrameSizeError, header.streamId, b"no room for priority fields")  #720 (line in Coconut source)
                return HeadersFrame(Just(_read_priority(body)), body[5:])  #722 (line in Coconut source)


        if not _coconut_match_check_7:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                if _coconut_match_args[0] == 2:  #724 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #724 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_65  #724 (line in Coconut source)
                    if not _coconut_match_kwargs:  #724 (line in Coconut source)
                        _coconut_match_check_7 = True  #724 (line in Coconut source)
            if _coconut_match_check_7:  #724 (line in Coconut source)
                body = _coconut_match_set_name_body  #724 (line in Coconut source)

                return PriorityFrame(_read_priority(body))  #724 (line in Coconut source)


        if not _coconut_match_check_7:  #726 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #726 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #726 (line in Coconut source)
                if _coconut_match_args[0] == 3:  #726 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #726 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_66  #726 (line in Coconut source)
                    if not _coconut_match_kwargs:  #726 (line in Coconut source)
                        _coconut_match_check_7 = True  #726 (line in Coconut source)
            if _coconut_match_check_7:  #726 (line in Coconut source)
                body = _coconut_match_set_name_body  #726 (line in Coconut source)

                return RSTStreamFrame(ErrorCode(_unword(body)))  #726 (line in Coconut source)


        if not _coconut_match_check_7:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("header" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                if _coconut_match_args[0] == 4:  #728 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("header")  #728 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #728 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_67  #728 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_68  #728 (line in Coconut source)
                    if not _coconut_match_kwargs:  #728 (line in Coconut source)
                        _coconut_match_check_7 = True  #728 (line in Coconut source)
            if _coconut_match_check_7:  #728 (line in Coconut source)
                header = _coconut_match_set_name_header  #728 (line in Coconut source)
                body = _coconut_match_set_name_body  #728 (line in Coconut source)

                n = header.payloadLength // 6  #729 (line in Coconut source)
                if n > 10:  #730 (line in Coconut source)
                    raise FrameDecodeError(  #731 (line in Coconut source)
                        EnhanceYourCalm, header.streamId, b"Settings is too large")  #732 (line in Coconut source)
                return SettingsFrame([  #734 (line in Coconut source)
                    (SettingsKey(key), value)  #735 (line in Coconut source)
                    for key, value in _struct.iter_unpack(">HI", body[:6 * n])])  #736 (line in Coconut source)


        if not _coconut_match_check_7:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #739 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("header" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                if _coconut_match_args[0] == 5:  #739 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("header")  #739 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #739 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_69  #739 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_70  #739 (line in Coconut source)
                    if not _coconut_match_kwargs:  #739 (line in Coconut source)
                        _coconut_match_check_7 = True  #739 (line in Coconut source)
            if _coconut_match_check_7:  #739 (line in Coconut source)
                header = _coconut_match_set_name_header  #739 (line in Coconut source)
                body = _coconut_match_set_name_body  #739 (line in Coconut source)

                if len(body) < 4:  #740 (line in Coconut source)
                    raise FrameDecodeError(  #741 (line in Coconut source)
                        FrameSizeError, header.streamId, b"no room for the promised stream id")  #742 (line in Coconut source)
                promised = clearExclusive(_unword(body))  #744 (line in Coconut source)
                if not isServerInitiated(promised):  #745 (line in Coconut source)
                    raise FrameDecodeError(  #746 (line in Coconut source)
                        ProtocolError,  #747 (line in Coconut source)
                        header.streamId,  #748 (line in Coconut source)
                        b"a promised stream must have an even identifier")  #749 (line in Coconut source)
                return PushPromiseFrame(promised, body[4:])  #751 (line in Coconut source)


        if not _coconut_match_check_7:  #753 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #753 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #753 (line in Coconut source)
                if _coconut_match_args[0] == 6:  #753 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #753 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_71  #753 (line in Coconut source)
                    if not _coconut_match_kwargs:  #753 (line in Coconut source)
                        _coconut_match_check_7 = True  #753 (line in Coconut source)
            if _coconut_match_check_7:  #753 (line in Coconut source)
                body = _coconut_match_set_name_body  #753 (line in Coconut source)

                return PingFrame(body)  #753 (line in Coconut source)


        if not _coconut_match_check_7:  #755 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #755 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #755 (line in Coconut source)
                if _coconut_match_args[0] == 7:  #755 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #755 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_72  #755 (line in Coconut source)
                    if not _coconut_match_kwargs:  #755 (line in Coconut source)
                        _coconut_match_check_7 = True  #755 (line in Coconut source)
            if _coconut_match_check_7:  #755 (line in Coconut source)
                body = _coconut_match_set_name_body  #755 (line in Coconut source)

                return (GoAwayFrame(  #756 (line in Coconut source)
                        clearExclusive(_unword(body)), ErrorCode(_unword(body[4:])), body[8:]))  #757 (line in Coconut source)


        if not _coconut_match_check_7:  #761 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #761 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("header" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #761 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #761 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("header")  #761 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #761 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_73  #761 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_74  #761 (line in Coconut source)
                    if not _coconut_match_kwargs:  #761 (line in Coconut source)
                        _coconut_match_check_7 = True  #761 (line in Coconut source)
            if _coconut_match_check_7:  #761 (line in Coconut source)
                header = _coconut_match_set_name_header  #761 (line in Coconut source)
                body = _coconut_match_set_name_body  #761 (line in Coconut source)

                window = clearExclusive(_unword(body))  #762 (line in Coconut source)
                if window == 0:  #763 (line in Coconut source)
                    raise FrameDecodeError(  #764 (line in Coconut source)
                        ProtocolError, header.streamId, b"window update must not be 0")  #765 (line in Coconut source)
                return WindowUpdateFrame(window)  #767 (line in Coconut source)


        if not _coconut_match_check_7:  #769 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #769 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                if _coconut_match_args[0] == 9:  #769 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #769 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_75  #769 (line in Coconut source)
                    if not _coconut_match_kwargs:  #769 (line in Coconut source)
                        _coconut_match_check_7 = True  #769 (line in Coconut source)
            if _coconut_match_check_7:  #769 (line in Coconut source)
                body = _coconut_match_set_name_body  #769 (line in Coconut source)

                return ContinuationFrame(body)  #769 (line in Coconut source)


        if not _coconut_match_check_7:  #771 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #771 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("kind" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("body" in _coconut_match_kwargs)):  #771 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #771 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("body")  #771 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_76  #771 (line in Coconut source)
                if not _coconut_match_kwargs:  #771 (line in Coconut source)
                    _coconut_match_check_7 = True  #771 (line in Coconut source)
            if _coconut_match_check_7:  #771 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #771 (line in Coconut source)
                body = _coconut_match_set_name_body  #771 (line in Coconut source)

                return UnknownFrame(FrameType(kind), body)  #771 (line in Coconut source)



        if _coconut_match_check_7 is False:  #711 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _payload', _coconut_match_args, _coconut_match_kwargs)  #711 (line in Coconut source)




__all__ = [  #774 (line in Coconut source)
    "Cancel",  #775 (line in Coconut source)
    "checkedHeader",  #776 (line in Coconut source)
    "checkFrameHeader",  #777 (line in Coconut source)
    "clearExclusive",  #778 (line in Coconut source)
    "CompressionError",  #779 (line in Coconut source)
    "ConnectError",  #780 (line in Coconut source)
    "connectionPreface",  #781 (line in Coconut source)
    "connectionPrefaceLength",  #782 (line in Coconut source)
    "ContinuationFrame",  #783 (line in Coconut source)
    "DataFrame",  #784 (line in Coconut source)
    "decodeFrame",  #785 (line in Coconut source)
    "decodeFrameHeader",  #786 (line in Coconut source)
    "decodeFramePayload",  #787 (line in Coconut source)
    "defaultFlags",  #788 (line in Coconut source)
    "defaultPayloadLength",  #789 (line in Coconut source)
    "defaultWindowSize",  #790 (line in Coconut source)
    "encodeFrame",  #791 (line in Coconut source)
    "encodeFrameChunks",  #792 (line in Coconut source)
    "encodeFrameHeader",  #793 (line in Coconut source)
    "encodeFramePayload",  #794 (line in Coconut source)
    "EncodeInfo",  #795 (line in Coconut source)
    "encodeInfo",  #796 (line in Coconut source)
    "EnhanceYourCalm",  #797 (line in Coconut source)
    "ErrorCode",  #798 (line in Coconut source)
    "FlowControlError",  #799 (line in Coconut source)
    "Frame",  #800 (line in Coconut source)
    "FrameContinuation",  #801 (line in Coconut source)
    "FrameData",  #802 (line in Coconut source)
    "FrameDecodeError",  #803 (line in Coconut source)
    "FrameFlags",  #804 (line in Coconut source)
    "FrameGoAway",  #805 (line in Coconut source)
    "FrameHeader",  #806 (line in Coconut source)
    "frameHeaderLength",  #807 (line in Coconut source)
    "FrameHeaders",  #808 (line in Coconut source)
    "FramePayload",  #809 (line in Coconut source)
    "framePayloadOf",  #810 (line in Coconut source)
    "framePayloadToFrameType",  #811 (line in Coconut source)
    "FramePing",  #812 (line in Coconut source)
    "FramePriority",  #813 (line in Coconut source)
    "FramePushPromise",  #814 (line in Coconut source)
    "FrameRSTStream",  #815 (line in Coconut source)
    "FrameSettings",  #816 (line in Coconut source)
    "FrameSizeError",  #817 (line in Coconut source)
    "FrameType",  #818 (line in Coconut source)
    "FrameWindowUpdate",  #819 (line in Coconut source)
    "fromErrorCode",  #820 (line in Coconut source)
    "fromFrameType",  #821 (line in Coconut source)
    "fromSettingsKey",  #822 (line in Coconut source)
    "GoAwayFrame",  #823 (line in Coconut source)
    "HeaderBlockFragment",  #824 (line in Coconut source)
    "HeadersFrame",  #825 (line in Coconut source)
    "HTTP11Required",  #826 (line in Coconut source)
    "InadequateSecurity",  #827 (line in Coconut source)
    "InternalError",  #828 (line in Coconut source)
    "isClientInitiated",  #829 (line in Coconut source)
    "isControl",  #830 (line in Coconut source)
    "isPaddingDefined",  #831 (line in Coconut source)
    "isServerInitiated",  #832 (line in Coconut source)
    "isWindowOverflow",  #833 (line in Coconut source)
    "maxFrameType",  #834 (line in Coconut source)
    "maxPayloadLength",  #835 (line in Coconut source)
    "maxWindowSize",  #836 (line in Coconut source)
    "minFrameType",  #837 (line in Coconut source)
    "NoError",  #838 (line in Coconut source)
    "Padding",  #839 (line in Coconut source)
    "PingFrame",  #840 (line in Coconut source)
    "Priority",  #841 (line in Coconut source)
    "PriorityFrame",  #842 (line in Coconut source)
    "ProtocolError",  #843 (line in Coconut source)
    "PushPromiseFrame",  #844 (line in Coconut source)
    "recommendedConcurrency",  #845 (line in Coconut source)
    "RefusedStream",  #846 (line in Coconut source)
    "RSTStreamFrame",  #847 (line in Coconut source)
    "setAck",  #848 (line in Coconut source)
    "setEndHeader",  #849 (line in Coconut source)
    "setEndStream",  #850 (line in Coconut source)
    "setExclusive",  #851 (line in Coconut source)
    "setPadded",  #852 (line in Coconut source)
    "setPriority",  #853 (line in Coconut source)
    "SettingsEnablePush",  #854 (line in Coconut source)
    "SettingsFrame",  #855 (line in Coconut source)
    "SettingsInitialWindowSize",  #856 (line in Coconut source)
    "SettingsKey",  #857 (line in Coconut source)
    "SettingsList",  #858 (line in Coconut source)
    "SettingsMaxConcurrentStreams",  #859 (line in Coconut source)
    "SettingsMaxFrameSize",  #860 (line in Coconut source)
    "SettingsMaxHeaderListSize",  #861 (line in Coconut source)
    "SettingsTimeout",  #862 (line in Coconut source)
    "SettingsTokenHeaderTableSize",  #863 (line in Coconut source)
    "SettingsValue",  #864 (line in Coconut source)
    "StreamClosed",  #865 (line in Coconut source)
    "StreamId",  #866 (line in Coconut source)
    "testAck",  #867 (line in Coconut source)
    "testEndHeader",  #868 (line in Coconut source)
    "testEndStream",  #869 (line in Coconut source)
    "testExclusive",  #870 (line in Coconut source)
    "testPadded",  #871 (line in Coconut source)
    "testPriority",  #872 (line in Coconut source)
    "toErrorCode",  #873 (line in Coconut source)
    "toFrameType",  #874 (line in Coconut source)
    "toSettingsKey",  #875 (line in Coconut source)
    "UnknownFrame",  #876 (line in Coconut source)
    "Weight",  #877 (line in Coconut source)
    "WindowSize",  #878 (line in Coconut source)
    "WindowUpdateFrame"]  #879 (line in Coconut source)
