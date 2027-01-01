#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24ac9ed0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Conduit/Zlib.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Zlib (from the conduit-extra package): compressing and
decompressing streams of bytes, in constant memory.

    runConduitRes(sourceFile("log.gz") .| ungzip .| linesUnboundedAsciiC .| lengthC)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
import zlib as _zlib  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.Data.Conduit import Chunk  #12 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #12 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #12 (line in Coconut source)
from prelude.Data.Conduit import Flush  #12 (line in Coconut source)
from prelude.Data.Conduit import Flush_  #12 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #12 (line in Coconut source)
from prelude.Data.Conduit import fuse  #12 (line in Coconut source)
from prelude.Data.Conduit import fuseLeftovers  #12 (line in Coconut source)
from prelude.Data.Conduit import leftover  #12 (line in Coconut source)
from prelude.Data.Conduit import _await_with  #12 (line in Coconut source)
from prelude.Data.Conduit import _done  #12 (line in Coconut source)
from prelude.Data.Conduit import _Yield  #12 (line in Coconut source)
from prelude.Data.Conduit.Combinators import peekForeverE  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _on_input  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _then  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import _yield_chunk  #26 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #28 (line in Coconut source)


_chunkSize = 32752  #30 (line in Coconut source)


class WindowBits(_coconut.NamedTuple("WindowBits", [("bits", 'int')])):  #33 (line in Coconut source)
    """
    newtype WindowBits = WindowBits Int
    -- the size of the window, as a power of 2, which also decides the format:
    --  8 to 15 is zlib's, 16 more than that is gzip's, and a negative number
    --  is a stream without a header
    """  #39 (line in Coconut source)


    #: defaultWindowBits :: WindowBits
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('bits',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        bits: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bits,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bits',))  #33 (line in Coconut source)

defaultWindowBits = WindowBits(15)  #43 (line in Coconut source)

_gzipWindowBits = WindowBits(31)  #45 (line in Coconut source)

_chunks: Conduit[bytes, Flush[bytes]] = awaitForever(_coconut_base_compose(Chunk, (_Yield, 0, False)))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
_unchunked: Conduit[Flush[bytes], bytes] = awaitForever(  #48 (line in Coconut source)
    lambda x: _yield_chunk(x.x) if (isinstance)(x, Chunk) else _done)  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def compressFlush(level: int, bits: WindowBits) -> Conduit[Flush[bytes], Flush[bytes]]:  #53 (line in Coconut source)
    """
    compressFlush :: (PrimMonad m, MonadThrow m) => Int -> WindowBits -> ConduitT (Flush ByteString) (Flush ByteString) m ()
    -- a flush makes everything before it available to whatever decompresses it
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(  #58 (line in Coconut source)
        lambda x: _compressing(_zlib.compressobj(level, _zlib.DEFLATED, bits.bits), Just(x)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compressFlush)  #53 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def compress(level: int, bits: WindowBits) -> Conduit[bytes, bytes]:  #63 (line in Coconut source)
    """
    compress :: (PrimMonad m, MonadThrow m) => Int -> WindowBits -> ConduitT ByteString ByteString m ()
    -- level goes from 0 (none) to 9 (the smallest), or is -1 for zlib's default
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_chunks, fuse(compressFlush(level, bits), _unchunked))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _give(bs: bytes) -> _C:  #71 (line in Coconut source)
    if bs:  #71 (line in Coconut source)
        return _coconut_tail_call_of(_Yield)(Chunk(bs))  #71 (line in Coconut source)
    return _done  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give)  #71 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _compressing(compressor: T.Any, x: Maybe[Flush[bytes]]) -> _C:  #74 (line in Coconut source)
        # (the compressor is made anew for each run, so it's safe that it's mutable)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Chunk)  #77 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(_coconut_case_item_0))[0]  #77 (line in Coconut source)
            return _then(  #78 (line in Coconut source)
                _give(compressor.compress(bs)), lambda: _await_with(_coconut_partial(_compressing, compressor)))  #79 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #83 (line in Coconut source)
            return _then(_give(compressor.flush(_zlib.Z_SYNC_FLUSH)), lambda: (  #84 (line in Coconut source)
                _then(_Yield(Flush_()), lambda: _await_with(_coconut_partial(_compressing, compressor)))))  #85 (line in Coconut source)
        return _give(compressor.flush())  #87 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('2 compressor, x', {"compressor": 'T.Any', "x": 'Maybe[Flush[bytes]]', "return": '_C'})  #74 (line in Coconut source)
    def _compressing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if not TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("compressor" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                    _coconut_match_set_name_compressor = _coconut_match_args[0]  #77 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #77 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #77 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #77 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #77 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #77 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                                    _coconut_match_set_name_bs = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                        _coconut_match_check_0 = True  #77 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #77 (line in Coconut source)
                                    _coconut_match_check_0 = None  #77 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Chunk, 'Chunk', 1, ())  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #77 (line in Coconut source)
                            _coconut_match_check_0 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    compressor = _coconut_match_set_name_compressor  #77 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #77 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(  #78 (line in Coconut source)
                        _give(compressor.compress(bs)), lambda: _await_with(_coconut_partial(_compressing, compressor)))  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("compressor" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                    _coconut_match_set_name_compressor = _coconut_match_args[0]  #81 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if (not TYPE_CHECKING or  #81 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_4,  #82 (line in Coconut source)
                        Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #83 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #81 (line in Coconut source)
                            _coconut_match_check_0 = None  #81 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    compressor = _coconut_match_set_name_compressor  #81 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(_give(compressor.flush(_zlib.Z_SYNC_FLUSH)), lambda: (  #84 (line in Coconut source)
                        _then(_Yield(Flush_()), lambda: _await_with(_coconut_partial(_compressing, compressor)))))  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("compressor" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_compressor = _coconut_match_args[0]  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                compressor = _coconut_match_set_name_compressor  #87 (line in Coconut source)

                return _coconut_tail_call_of(_give)(compressor.flush())  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compressing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #74 (line in Coconut source)




@_coconut_tco  #90 (line in Coconut source)
def decompressFlush(bits: WindowBits) -> Conduit[Flush[bytes], Flush[bytes]]:  #90 (line in Coconut source)
    """
    decompressFlush :: (PrimMonad m, MonadThrow m) => WindowBits -> ConduitT (Flush ByteString) (Flush ByteString) m ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(_on_input)(lambda x: _decompressing(_zlib.decompressobj(bits.bits), Just(x)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompressFlush)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def decompress(bits: WindowBits) -> Conduit[bytes, bytes]:  #97 (line in Coconut source)
    """
    decompress :: (PrimMonad m, MonadThrow m) => WindowBits -> ConduitT ByteString ByteString m ()
    -- stops at the end of the compressed data, and puts back whatever comes
    --  after it. If the data isn't valid, it raises a zlib.error.
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(fuseLeftovers)(  #103 (line in Coconut source)
        lambda xs: [x.x for x in xs if (isinstance)(x, Chunk)],  #104 (line in Coconut source)
        _chunks,  #105 (line in Coconut source)
        fuse(decompressFlush(bits), _unchunked))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompress)  #97 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _decompressing(decompressor: T.Any, x: Maybe[Flush[bytes]]) -> _C:  #110 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.bool():  #112 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #112 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Chunk)  #112 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(_coconut_case_item_1))[0]  #112 (line in Coconut source)
            return _inflating(  #112 (line in Coconut source)
                decompressor, decompressor.decompress(bs, _chunkSize))  #113 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #115 (line in Coconut source)
            flush = _coconut_sentinel  #115 (line in Coconut source)
            return _then(  #115 (line in Coconut source)
                _Yield(flush), lambda: _await_with(_coconut_partial(_decompressing, decompressor)))  #116 (line in Coconut source)
        return _done  #118 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('2 decompressor, x', {"decompressor": 'T.Any', "x": 'Maybe[Flush[bytes]]', "return": '_C'})  #110 (line in Coconut source)
    def _decompressing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_sentinel  #110 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if not TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #112 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("decompressor" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                    _coconut_match_set_name_decompressor = _coconut_match_args[0]  #112 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #112 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #112 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #112 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_6[0]  #112 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, Chunk if TYPE_CHECKING or _coconut_type(Chunk) is _coconut_type else _coconut_checkable(Chunk)):  #112 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #112 (line in Coconut source)
                                    _coconut_match_set_name_bs = _coconut_match_temp_9[0]  #112 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                        _coconut_match_check_1 = True  #112 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #112 (line in Coconut source)
                                    _coconut_match_check_1 = None  #112 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_8, Chunk, 'Chunk', 1, ())  #112 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #112 (line in Coconut source)
                            _coconut_match_check_1 = None  #112 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #112 (line in Coconut source)
                if _coconut_match_check_1:  #112 (line in Coconut source)
                    decompressor = _coconut_match_set_name_decompressor  #112 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #112 (line in Coconut source)

                    return _coconut_tail_call_of(_inflating)(  #112 (line in Coconut source)
                        decompressor, decompressor.decompress(bs, _chunkSize))  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #115 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("decompressor" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_decompressor = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #115 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #115 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_flush = _coconut_match_temp_11[0]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_1 = True  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #115 (line in Coconut source)
                            _coconut_match_check_1 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    decompressor = _coconut_match_set_name_decompressor  #115 (line in Coconut source)
                    flush = _coconut_match_set_name_flush  #115 (line in Coconut source)

                    return _coconut_tail_call_of(_then)(  #115 (line in Coconut source)
                        _Yield(flush), lambda: _await_with(_coconut_partial(_decompressing, decompressor)))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2:  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)

                return _done  #118 (line in Coconut source)



        if not _coconut_match_check_1:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decompressing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #110 (line in Coconut source)




@_coconut_tco  #121 (line in Coconut source)
def _inflating(decompressor: T.Any, bs: bytes) -> _C:  #121 (line in Coconut source)
    """Yields what's been decompressed, a chunk at a time, since it can be far bigger than its input."""  #122 (line in Coconut source)
    if decompressor.unused_data:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_give(bs), lambda: leftover(Chunk(decompressor.unused_data)))  #124 (line in Coconut source)
    if len(bs) == _chunkSize or decompressor.unconsumed_tail:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_then)(_give(bs), lambda: (  #126 (line in Coconut source)
            _inflating(  #127 (line in Coconut source)
                decompressor,  #128 (line in Coconut source)
                decompressor.decompress(decompressor.unconsumed_tail, _chunkSize))))  #129 (line in Coconut source)
    return _coconut_tail_call_of(_then)(_give(bs), lambda: _await_with(_coconut_partial(_decompressing, decompressor)))  #132 (line in Coconut source)


#: gzip :: (MonadThrow m, PrimMonad m) => ConduitT ByteString ByteString m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflating)  #121 (line in Coconut source)


gzip: Conduit[bytes, bytes] = compress(1, _gzipWindowBits)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)

#: ungzip :: (PrimMonad m, MonadThrow m) => ConduitT ByteString ByteString m ()
#: -- a gzip file can be several in a row: multiple(ungzip) decompresses them all
ungzip: Conduit[bytes, bytes] = decompress(_gzipWindowBits)  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def multiple(inner: Conduit[bytes, T.Any]) -> Conduit[bytes, T.Any]:  #143 (line in Coconut source)
    """
    multiple :: Monad m => ConduitT ByteString a m () -> ConduitT ByteString a m ()
    -- runs inner again and again until the input ends
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(peekForeverE)(inner)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiple)  #143 (line in Coconut source)


__all__ = [  #151 (line in Coconut source)
    "WindowBits",  #152 (line in Coconut source)
    "defaultWindowBits",  #153 (line in Coconut source)
    "compressFlush",  #154 (line in Coconut source)
    "compress",  #155 (line in Coconut source)
    "decompressFlush",  #156 (line in Coconut source)
    "decompress",  #157 (line in Coconut source)
    "gzip",  #158 (line in Coconut source)
    "ungzip",  #159 (line in Coconut source)
    "multiple"]  #160 (line in Coconut source)
