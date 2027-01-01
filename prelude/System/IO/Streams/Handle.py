#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb9ff7601

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/IO/Streams/Handle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Handle (the io-streams package): streams from handles, and
handles from streams.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import io as _io  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.ByteString import hGetSome  #11 (line in Coconut source)
from prelude.Data.ByteString import hPut  #11 (line in Coconut source)
from prelude.System.IO import hFlush  #12 (line in Coconut source)
import prelude.System.IO as _IO  #13 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import lockingInputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import lockingOutputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import read  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import unRead  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import write  #14 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def handleToInputStream(handle: T.Any) -> IO[InputStream[bytes]]:  #27 (line in Coconut source)
    """
    handleToInputStream :: Handle -> IO (InputStream ByteString)
    -- (Close the handle yourself, or with atEndOfInput.)
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(hGetSome(handle, 32752).__fmap__(lambda bs: Just(bs) if bs else nothing))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleToInputStream)  #27 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def handleToOutputStream(handle: T.Any) -> IO[OutputStream[bytes]]:  #35 (line in Coconut source)
    """
    handleToOutputStream :: Handle -> IO (OutputStream ByteString)
    -- writing b"", or the end, flushes the handle
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(_coconut_partial(_put, handle))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleToOutputStream)  #35 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def _put(handle: T.Any, x: Maybe[bytes]) -> IO[Unit]:  #43 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_item_0 = x  #45 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #45 (line in Coconut source)
        if _coconut.bool():  #45 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0) or _coconut.isinstance(_coconut_case_item_0, Just))  #45 (line in Coconut source)
            return hFlush(handle)  #45 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #46 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #46 (line in Coconut source)
            return hPut(handle, bs)  #46 (line in Coconut source)


        raise _coconut.NotImplementedError  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('2 handle, x', {"handle": 'T.Any', "x": 'Maybe[bytes]', "return": 'IO[Unit]'})  #43 (line in Coconut source)
    def _put(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #43 (line in Coconut source)
        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_check_0 = False  #45 (line in Coconut source)
                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #45 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)

                if not _coconut_match_check_0:  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #45 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == b""):  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)

            if _coconut_match_check_0:  #45 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #45 (line in Coconut source)

                return _coconut_tail_call_of(hFlush)(handle)  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("handle" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #46 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_5[0]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #46 (line in Coconut source)
                        _coconut_match_check_0 = None  #46 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #46 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #46 (line in Coconut source)

                return _coconut_tail_call_of(hPut)(handle, bs)  #46 (line in Coconut source)



        if not _coconut_match_check_0:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #43 (line in Coconut source)




@_coconut_tco  #49 (line in Coconut source)
def handleToStreams(handle: T.Any) -> IO[(_coconut.typing.Tuple[InputStream[bytes], OutputStream[bytes]])]:  #49 (line in Coconut source)
    """
    handleToStreams :: Handle -> IO (InputStream ByteString, OutputStream ByteString)
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(handleToInputStream(handle).__bind__)(  #53 (line in Coconut source)
        lambda source: handleToOutputStream(handle).__fmap__(lambda sink: (source, sink)))  #54 (line in Coconut source)


# Handles that are streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleToStreams)  #49 (line in Coconut source)


class _Input(_io.RawIOBase):  #61 (line in Coconut source)
    """A file whose contents are an input stream's."""  #62 (line in Coconut source)

    def __init__(self, stream: InputStream[bytes]) -> None:  #64 (line in Coconut source)
        self.stream = stream  # NOQA (initialization)  #65 (line in Coconut source)


    def readable(self) -> bool:  #67 (line in Coconut source)
        return True  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def readinto(self, buffer: T.Any, /) -> int:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_read_into)(self.stream, buffer)  #69 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #69 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _next_bytes(stream: InputStream[bytes], x: Maybe[bytes]) -> bytes:  #72 (line in Coconut source)
        """Bytes from a stream, of which none are its end."""  #72 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.bool():  #75 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #75 (line in Coconut source)
            return _next_bytes(stream, unIO(read(stream)))  #75 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #76 (line in Coconut source)
            bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #76 (line in Coconut source)
            return bs  #76 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #77 (line in Coconut source)
            return b""  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('2 stream, x', {"stream": 'InputStream[bytes]', "x": 'Maybe[bytes]', "return": 'bytes'})  #72 (line in Coconut source)
    def _next_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """Bytes from a stream, of which none are its end."""  #72 (line in Coconut source)
        while True:  #72 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_sentinel  #72 (line in Coconut source)
            if not _coconut_match_check_1:  #75 (line in Coconut source)
                if not TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #75 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #75 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("stream" not in _coconut_match_kwargs):  #75 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_args[0]  #75 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1]  #75 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #75 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                            if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == b""):  #75 (line in Coconut source)
                                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                    _coconut_match_check_1 = True  #75 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #75 (line in Coconut source)
                                _coconut_match_check_1 = None  #75 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #75 (line in Coconut source)
                    if _coconut_match_check_1:  #75 (line in Coconut source)
                        stream = _coconut_match_set_name_stream  #75 (line in Coconut source)

                        try:  #75 (line in Coconut source)
                            _coconut_tre_check_0 = _next_bytes is _coconut_recursive_func_0  #75 (line in Coconut source)
                        except _coconut.NameError:  #75 (line in Coconut source)
                            _coconut_tre_check_0 = False  #75 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #75 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (stream, unIO(read(stream)),), {}  #75 (line in Coconut source)
                            continue  #75 (line in Coconut source)
                        else:  #75 (line in Coconut source)
                            return _coconut_tail_call_of(_next_bytes)(stream, unIO(read(stream)))  #75 (line in Coconut source)


            if not _coconut_match_check_1:  #76 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #76 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1]  #76 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #76 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #76 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #76 (line in Coconut source)
                                _coconut_match_set_name_bs = _coconut_match_temp_9[0]  #76 (line in Coconut source)
                                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                    _coconut_match_check_1 = True  #76 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #76 (line in Coconut source)
                                _coconut_match_check_1 = None  #76 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #76 (line in Coconut source)
                    if _coconut_match_check_1:  #76 (line in Coconut source)
                        bs = _coconut_match_set_name_bs  #76 (line in Coconut source)

                        return bs  #76 (line in Coconut source)

            if not _coconut_match_check_1:  #77 (line in Coconut source)
                if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #77 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_1 = True  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #77 (line in Coconut source)
                            _coconut_match_check_1 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #77 (line in Coconut source)
                if _coconut_match_check_1:  #77 (line in Coconut source)

                    return b""  #77 (line in Coconut source)



            if not _coconut_match_check_1:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _next_bytes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #72 (line in Coconut source)
            return None  #72 (line in Coconut source)

    _coconut_recursive_func_0 = _next_bytes  #72 (line in Coconut source)



def _read_into(stream: InputStream[bytes], buffer: T.Any) -> int:  #80 (line in Coconut source)
    bs, size = _next_bytes(stream, Just(b"")), len(buffer)  #81 (line in Coconut source)
    if len(bs) > size:  #82 (line in Coconut source)
        unIO(unRead(bs[size:], stream))  #83 (line in Coconut source)
    n = min(size, len(bs))  #84 (line in Coconut source)
    buffer[:n] = bs[:n]  # NOQA (it's what readinto is for)  #85 (line in Coconut source)
    return n  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_into)  #80 (line in Coconut source)


class _Output(_io.RawIOBase):  #89 (line in Coconut source)
    """A file that writes to an output stream, and ends it when it's closed."""  #90 (line in Coconut source)

    def __init__(self, stream: OutputStream[bytes]) -> None:  #92 (line in Coconut source)
        self.stream = stream  # NOQA (initialization)  #93 (line in Coconut source)


    def writable(self) -> bool:  #95 (line in Coconut source)
        return True  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def write(self, data: T.Any, /) -> int:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_put_all)(self.stream, bytes(data))  #97 (line in Coconut source)


    def flush(self) -> None:  #99 (line in Coconut source)
        if not self.closed:  #100 (line in Coconut source)
            unIO(write(Just(b""), self.stream))  #101 (line in Coconut source)


    def close(self) -> None:  #103 (line in Coconut source)
        if not self.closed:  #104 (line in Coconut source)
            super().close()  #105 (line in Coconut source)
            unIO(write(nothing, self.stream))  #106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)

def _put_all(stream: OutputStream[bytes], bs: bytes) -> int:  #109 (line in Coconut source)
    if bs:  #110 (line in Coconut source)
        unIO(write(Just(bs), stream))  #111 (line in Coconut source)
    return len(bs)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_all)  #109 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def inputStreamToHandle(stream: InputStream[bytes]) -> IO[T.Any]:  #115 (line in Coconut source)
    """
    inputStreamToHandle :: InputStream ByteString -> IO Handle
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(lockingInputStream(stream).__fmap__)(_coconut_base_compose(_Input, (_io.BufferedReader, 0, False)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputStreamToHandle)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def outputStreamToHandle(stream: OutputStream[bytes]) -> IO[T.Any]:  #122 (line in Coconut source)
    """
    outputStreamToHandle :: OutputStream ByteString -> IO Handle
    -- without a buffer. Closing it ends the stream.
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(lockingOutputStream(stream).__fmap__)(_Output)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputStreamToHandle)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def streamPairToHandle(  #130 (line in Coconut source)
    source: InputStream[bytes],  #131 (line in Coconut source)
    sink: OutputStream[bytes]  #132 (line in Coconut source)
    ) -> IO[T.Any]:  #133 (line in Coconut source)
    """
    streamPairToHandle :: InputStream ByteString -> OutputStream ByteString -> IO Handle
    -- both of them; flush it after writing
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(lockingInputStream(source).__bind__)(lambda ours: lockingOutputStream(sink).__fmap__(  #138 (line in Coconut source)
        lambda theirs: _io.BufferedRWPair(_Input(ours), _Output(theirs))))  #139 (line in Coconut source)


# The standard streams:


#: stdin :: InputStream ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamPairToHandle)  #130 (line in Coconut source)


stdin: InputStream[bytes] = unIO(  #147 (line in Coconut source)
    handleToInputStream(_IO.stdin).__bind__(lockingInputStream))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

#: stdout :: OutputStream ByteString
stdout: OutputStream[bytes] = unIO(  #152 (line in Coconut source)
    handleToOutputStream(_IO.stdout).__bind__(lockingOutputStream))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)

#: stderr :: OutputStream ByteString
stderr: OutputStream[bytes] = unIO(  #157 (line in Coconut source)
    handleToOutputStream(_IO.stderr).__bind__(lockingOutputStream))  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)


__all__ = [  #162 (line in Coconut source)
    "handleToInputStream",  #163 (line in Coconut source)
    "handleToOutputStream",  #164 (line in Coconut source)
    "handleToStreams",  #165 (line in Coconut source)
    "inputStreamToHandle",  #166 (line in Coconut source)
    "outputStreamToHandle",  #167 (line in Coconut source)
    "streamPairToHandle",  #168 (line in Coconut source)
    "stdin",  #169 (line in Coconut source)
    "stdout",  #170 (line in Coconut source)
    "stderr"]  #171 (line in Coconut source)
