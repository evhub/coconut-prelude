#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x82c5c670

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/WebSockets/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Stream: what a connection reads from and writes to, which is
usually a socket.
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



import io as _io  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
import prelude.base.http1 as _H  #13 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #14 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #14 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #14 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #14 (line in Coconut source)


class Stream(_coconut.NamedTuple("Stream", [("reader", 'T.Any'), ("write_bytes", '_coconut.typing.Callable[[bytes], T.Any]'), ("end", '_coconut.typing.Callable[[], T.Any]')])):  #17 (line in Coconut source)
    """
    data Stream
    -- made by makeStream or makeSocketStream
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('reader', 'write_bytes', 'end')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        reader: T.Any  #17 (line in Coconut source)
        write_bytes: _coconut.typing.Callable[[bytes], T.Any]  #17 (line in Coconut source)
        end: _coconut.typing.Callable[[], T.Any]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader, write_bytes, end,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    def __repr__(self) -> str:  #22 (line in Coconut source)
        return "<Stream>"  #22 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader', 'write_bytes', 'end'))  #22 (line in Coconut source)

class _Source(_io.RawIOBase):  #25 (line in Coconut source)
    """What an action gives, a piece at a time, for a BufferedReader to read."""  #26 (line in Coconut source)

    def __init__(self, receive: IO[Maybe[bytes]]) -> None:  #28 (line in Coconut source)
        self._receive = receive  # NOQA (what it reads from)  #29 (line in Coconut source)
        self._rest = memoryview(b"")  # NOQA (what's left of the last piece)  #30 (line in Coconut source)
        self._ended = False  # NOQA (whether there's nothing more)  #31 (line in Coconut source)


    def readable(self) -> bool:  #33 (line in Coconut source)
        return True  #33 (line in Coconut source)


    def _next_piece(self) -> None:  #35 (line in Coconut source)
        while not self._rest and not self._ended:  #36 (line in Coconut source)
            self._take(unIO(self._receive))  #37 (line in Coconut source)


    if TYPE_CHECKING:  #39 (line in Coconut source)
        def _take(self, piece: Maybe[bytes]) -> None:  #39 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #39 (line in Coconut source)
                if _coconut.isinstance(piece, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(piece, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #39 (line in Coconut source)
                    pass  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut.match_must_be_total(piece)  #39 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
            if _coconut.isinstance(piece, Just):  #41 (line in Coconut source)
                _coconut_case_piece_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(piece))[0]  #41 (line in Coconut source)
                self._rest = memoryview(_coconut_case_piece_0)  # NOQA (what's left of the last piece)  #42 (line in Coconut source)
                return None  #41 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
            if _coconut.is_instance(piece, _coconut_case_instance_0):  #43 (line in Coconut source)
                self._ended = True  # NOQA (whether there's nothing more)  #44 (line in Coconut source)

                return None  #43 (line in Coconut source)
            raise _coconut.NotImplementedError  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        @_coconut_match_params('2 self, piece', {"piece": 'Maybe[bytes]', "return": 'None'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def _take(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            if not _coconut_match_check_0:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #41 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #41 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_piece = _coconut_match_temp_1[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #41 (line in Coconut source)
                            _coconut_match_check_0 = None  #41 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    self = _coconut_match_set_name_self  #41 (line in Coconut source)
                    piece = _coconut_match_set_name_piece  #41 (line in Coconut source)

                    self._rest = memoryview(piece)  # NOQA (what's left of the last piece)  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #43 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #43 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #43 (line in Coconut source)
                            _coconut_match_check_0 = None  #43 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    self = _coconut_match_set_name_self  #43 (line in Coconut source)

                    self._ended = True  # NOQA (whether there's nothing more)  #44 (line in Coconut source)


            if not _coconut_match_check_0:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #39 (line in Coconut source)




    def readinto(self, buffer: T.Any) -> int:  #46 (line in Coconut source)
        self._next_piece()  #47 (line in Coconut source)
        size = min(len(buffer), len(self._rest))  #48 (line in Coconut source)
        buffer[:size] = self._rest[:size]  # NOQA (this is what it's for)  #49 (line in Coconut source)
        self._rest = self._rest[size:]  # NOQA (what's left of the last piece)  #50 (line in Coconut source)
        return size  #51 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #51 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

def makeStream(receive: IO[Maybe[bytes]], send: _coconut.typing.Callable[[Maybe[bytes]], IO[Unit]]) -> Stream:  #54 (line in Coconut source)
    """
    makeStream :: IO (Maybe ByteString) -> (Maybe ByteString -> IO ()) -> IO Stream
    -- from an action that gives the next piece of what's received, or Nothing
    --  at the end, and one that sends some, or, given Nothing, closes it
    """  #59 (line in Coconut source)
    return Stream(  #60 (line in Coconut source)
        _io.BufferedReader(_Source(receive), 65536),  #61 (line in Coconut source)
        lambda data: unIO(send(Just(data))),  #62 (line in Coconut source)
        lambda: unIO(send(nothing)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeStream)  #54 (line in Coconut source)


def makeSocketStream(sock: T.Any) -> Stream:  #67 (line in Coconut source)
    """
    makeSocketStream :: Socket -> IO Stream
    """  #70 (line in Coconut source)
    _coconut_where_connection_0 = _H.Connection(sock)  #72 (line in Coconut source)


    return Stream(_coconut_where_connection_0.reader, _coconut_where_connection_0.send, _coconut_where_connection_0.close)  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSocketStream)  #67 (line in Coconut source)


@do  #75 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
async def makeEchoStream() -> IO[Stream]:  #76 (line in Coconut source)
    """
    makeEchoStream :: IO Stream
    -- where what's written is what's read
    """  #80 (line in Coconut source)
    pieces: Chan[Maybe[bytes]] = await newChan  #81 (line in Coconut source)
    return IO.__pure__(makeStream(readChan(pieces), _coconut_partial(writeChan, pieces)))  #82 (line in Coconut source)



@_coconut_tco  #85 (line in Coconut source)
def write(stream: Stream, data: bytes) -> IO[Unit]:  #85 (line in Coconut source)
    """
    write :: Stream -> ByteString -> IO ()
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(IO(lambda: stream.write_bytes(data)), IO.__pure__(()))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def close(stream: Stream) -> IO[Unit]:  #92 (line in Coconut source)
    """
    close :: Stream -> IO ()
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(IO(stream.end), IO.__pure__(()))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #92 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "Stream",  #100 (line in Coconut source)
    "makeStream",  #101 (line in Coconut source)
    "makeSocketStream",  #102 (line in Coconut source)
    "write",  #103 (line in Coconut source)
    "close",  #104 (line in Coconut source)
    "makeEchoStream"]  #105 (line in Coconut source)
