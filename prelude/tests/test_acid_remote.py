#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4fb65de

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_acid_remote.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.Acid.Remote."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.do_notation import do  #5 (line in Coconut source)
from prelude.base.foldable import mapM_  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #9 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently_  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #10 (line in Coconut source)
from prelude.Control.Exception import bracket  #11 (line in Coconut source)
from prelude.Control.Exception import finally_  #11 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #12 (line in Coconut source)
from prelude.Control.Monad.State import modify  #13 (line in Coconut source)
from prelude.Control.Monad.State import state  #13 (line in Coconut source)
from prelude.Data.Acid import AcidState  #14 (line in Coconut source)
from prelude.Data.Acid import Query  #14 (line in Coconut source)
from prelude.Data.Acid import Update  #14 (line in Coconut source)
from prelude.Data.Acid import acidEvent  #14 (line in Coconut source)
from prelude.Data.Acid import closeAcidState  #14 (line in Coconut source)
from prelude.Data.Acid import createArchive  #14 (line in Coconut source)
from prelude.Data.Acid import createCheckpoint  #14 (line in Coconut source)
from prelude.Data.Acid import openLocalStateFrom  #14 (line in Coconut source)
from prelude.Data.Acid import query  #14 (line in Coconut source)
from prelude.Data.Acid import update  #14 (line in Coconut source)
from prelude.Data.Acid.Advanced import groupUpdates  #26 (line in Coconut source)
from prelude.Data.Acid.Memory import openMemoryState  #27 (line in Coconut source)
from prelude.Data.Acid.Remote import AcidStateClosed  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import AuthenticationError  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import CommChannel  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import RemoteConnectionError  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import acidServer_  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import openRemoteState  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import processRemoteState  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import sharedSecretCheck  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import sharedSecretPerform  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import skipAuthenticationCheck  #28 (line in Coconut source)
from prelude.Data.Acid.Remote import skipAuthenticationPerform  #28 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #41 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #41 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #41 (line in Coconut source)
from prelude.Network.Socket import Socket  #41 (line in Coconut source)
from prelude.Network.Socket import Stream  #41 (line in Coconut source)
from prelude.Network.Socket import bind  #41 (line in Coconut source)
from prelude.Network.Socket import close  #41 (line in Coconut source)
from prelude.Network.Socket import connect  #41 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #41 (line in Coconut source)
from prelude.Network.Socket import listen  #41 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #41 (line in Coconut source)
from prelude.Network.Socket import socket  #41 (line in Coconut source)
from prelude.Network.Socket import socketPort  #41 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #41 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #57 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #57 (line in Coconut source)
from prelude.tests.helpers import raised  #58 (line in Coconut source)


class Total(_coconut.NamedTuple("Total", [("n", 'int')])):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('n',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        n: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #61 (line in Coconut source)


@acidEvent  #64 (line in Coconut source)
@_coconut_tco  #65 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
def add(n: int) -> Update[Total, int]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(Update)(state(lambda s: (s.n + n, Total(s.n + n))))  #66 (line in Coconut source)



@acidEvent  #69 (line in Coconut source)
@_coconut_tco  #70 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
def divide(n: int) -> Update[Total, Unit]:  #70 (line in Coconut source)
    return _coconut_tail_call_of(Update)(modify(lambda s: Total(s.n // n)))  #70 (line in Coconut source)


@acidEvent  #72 (line in Coconut source)
@_coconut_tco  #73 (line in Coconut source)
@_coconut_lazy_annotated  #73 (line in Coconut source)
def total() -> Query[Total, int]:  #73 (line in Coconut source)
    return _coconut_tail_call_of(Query)(asks(((lambda _coconut_obj: _coconut_obj.n) if TYPE_CHECKING else _coconut.operator.attrgetter("n"))))  #73 (line in Coconut source)


@acidEvent  #75 (line in Coconut source)
@_coconut_tco  #76 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
def divided(n: int) -> Query[Total, int]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(Query)(asks(lambda s: s.n // n))  #76 (line in Coconut source)



LOCALHOST = tupleToHostAddress((127, 0, 0, 1))  #79 (line in Coconut source)


@do  #82 (line in Coconut source)
@_coconut_lazy_annotated  #83 (line in Coconut source)
async def _listener(port: int=0) -> IO[Socket]:  #83 (line in Coconut source)
    s = await socket(AF_INET, Stream, defaultProtocol)  #84 (line in Coconut source)
    await setSocketOption(s, ReuseAddr, 1)  #85 (line in Coconut source)
    await bind(s, SockAddrInet(port, LOCALHOST))  #86 (line in Coconut source)
    await listen(s, 5)  #87 (line in Coconut source)
    return IO.__pure__(s)  #88 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def serving(  #91 (line in Coconut source)
    acid: AcidState[Total],  #92 (line in Coconut source)
    use: _coconut.typing.Callable[[AcidState[Total]], IO[_coconut_typevar_A_0]],  #93 (line in Coconut source)
    allows: _coconut.typing.Callable[[CommChannel], IO[bool]]=skipAuthenticationCheck,  #94 (line in Coconut source)
    authenticate: _coconut.typing.Callable[[CommChannel], IO[Unit]]=skipAuthenticationPerform) -> _coconut_typevar_A_0:  #95 (line in Coconut source)
    """Uses a state over a connection."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #98 (line in Coconut source)
        (finally_)  #105 (line in Coconut source)
        (bracket(_listener(), close, lambda listener: withAsync(  #98 (line in Coconut source)
        acidServer_(allows, listener, acid),  #99 (line in Coconut source)
        lambda _: socketPort(listener).__bind__(lambda port: bracket(  #100 (line in Coconut source)
            openRemoteState(authenticate, "127.0.0.1", port, Total(0)),  #101 (line in Coconut source)
            closeAcidState,  #102 (line in Coconut source)
            use)))),  #103 (line in Coconut source)
        closeAcidState(acid)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serving)  #91 (line in Coconut source)


def test_a_remote_state(tmp_path: T.Any) -> None:  #108 (line in Coconut source)
    @do  #109 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AcidState": lambda: not TYPE_CHECKING and AcidState, "Total": lambda: not TYPE_CHECKING and Total, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #110 (line in Coconut source)
    async def using(remote: AcidState[Total]) -> IO[T.List[int]]:  #110 (line in Coconut source)
        a = await update(remote, add(3))  #111 (line in Coconut source)
        b = await query(remote, total())  #112 (line in Coconut source)
        await createCheckpoint(remote)  #113 (line in Coconut source)
        await createArchive(remote)  #114 (line in Coconut source)
        await groupUpdates(remote, [add(1),] * 50)  #115 (line in Coconut source)
        c = await query(remote, total())  #116 (line in Coconut source)
        return IO.__pure__([a, b, c])  #117 (line in Coconut source)


    directory = str(tmp_path)  #119 (line in Coconut source)
    assert serving(unIO(openLocalStateFrom(directory, Total(0))), using) == [3, 3, 53]  #120 (line in Coconut source)
    assert (tmp_path / "Archive").exists()  #121 (line in Coconut source)
    acid = unIO(openLocalStateFrom(directory, Total(0)))  #122 (line in Coconut source)
    assert unIO(query(acid, total())) == 53  #123 (line in Coconut source)
    unIO(closeAcidState(acid))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_remote_state)  #108 (line in Coconut source)


def test_many_at_once() -> None:  #127 (line in Coconut source)
    use = lambda remote: forConcurrently_(range(1, 6), lambda n: (  #128 (line in Coconut source)
        mapM_(lambda _: update(remote, add(n)), range(20))  #129 (line in Coconut source)
        )).__bind__(lambda _: query(remote, total()))  #130 (line in Coconut source)
    assert serving(unIO(openMemoryState(Total(0))), use) == 300  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_at_once)  #127 (line in Coconut source)


def test_an_event_that_fails() -> None:  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def using(remote: AcidState[Total]) -> IO[int]:  #135 (line in Coconut source)
        assert (  #136 (line in Coconut source)
            (isinstance)(  #138 (line in Coconut source)
            raised(lambda: unIO(update(remote, divide(0)))),  #137 (line in Coconut source)
            RemoteConnectionError))  #138 (line in Coconut source)
        assert (  #140 (line in Coconut source)
            (isinstance)(  #142 (line in Coconut source)
            raised(lambda: unIO(query(remote, divided(0)))),  #141 (line in Coconut source)
            RemoteConnectionError))  #142 (line in Coconut source)
        return _coconut_tail_call_of(update)(remote, add(1))  #144 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"AcidState": lambda: AcidState, "Total": lambda: Total, "IO": lambda: IO, "int": lambda: int})  #135 (line in Coconut source)


    assert serving(unIO(openMemoryState(Total(0))), using) == 1  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_event_that_fails)  #134 (line in Coconut source)


def test_a_shared_secret() -> None:  #149 (line in Coconut source)
    allows = sharedSecretCheck(frozenset({b"open", b"sesame"}))  #150 (line in Coconut source)
    assert serving(  #151 (line in Coconut source)
        unIO(openMemoryState(Total(0))),  #152 (line in Coconut source)
        _coconut_complex_partial(update, {1: add(1)}, 2, ()),  #153 (line in Coconut source)
        allows,  #154 (line in Coconut source)
        sharedSecretPerform(b"sesame")  #155 (line in Coconut source)
        ) == 1  #156 (line in Coconut source)
    assert (isinstance)(raised(lambda: serving(  #157 (line in Coconut source)
        unIO(openMemoryState(Total(0))),  #158 (line in Coconut source)
        _coconut_complex_partial(update, {1: add(1)}, 2, ()),  #159 (line in Coconut source)
        allows,  #160 (line in Coconut source)
        sharedSecretPerform(b"guess"))),  #161 (line in Coconut source)
        AuthenticationError)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_shared_secret)  #149 (line in Coconut source)


def test_after_closing() -> None:  #165 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def using(remote: AcidState[Total]) -> IO[None]:  #166 (line in Coconut source)
        unIO(closeAcidState(remote))  #167 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(update(remote, add(1)))), AcidStateClosed)  #168 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(query(remote, total()))), AcidStateClosed)  #169 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(None)  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"AcidState": lambda: AcidState, "Total": lambda: Total, "IO": lambda: IO})  #166 (line in Coconut source)


    assert serving(unIO(openMemoryState(Total(0))), using) is None  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_after_closing)  #165 (line in Coconut source)


def test_a_connection_that_is_lost() -> None:  #175 (line in Coconut source)
    """A query is asked again on the next connection, but an update isn't."""  #176 (line in Coconut source)
    acid = unIO(openMemoryState(Total(7)))  #177 (line in Coconut source)
    sockets: T.List[Socket] = []  #178 (line in Coconut source)

    @do  #180 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "CommChannel": lambda: not TYPE_CHECKING and CommChannel})  #181 (line in Coconut source)
    async def connecting(port: int) -> IO[CommChannel]:  #181 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #182 (line in Coconut source)
        await connect(s, SockAddrInet(port, LOCALHOST))  #183 (line in Coconut source)
        await IO(lambda: sockets.append(s))  #184 (line in Coconut source)
        # the first connection doesn't pass anything on
        silent = len(sockets) in (1, 3)  #186 (line in Coconut source)
        return IO.__pure__(CommChannel(  #187 (line in Coconut source)
            (lambda _: IO.__pure__(())) if silent else _coconut_partial(sendAll, s),  #188 (line in Coconut source)
            (lambda _: threadDelay(100000).__fmap__(const(b""))) if silent else _coconut_partial(recv, s),  #189 (line in Coconut source)
            close(s)))  #190 (line in Coconut source)


    @do  #193 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #194 (line in Coconut source)
    async def losing() -> IO[(_coconut.typing.Tuple[int, int])]:  #194 (line in Coconut source)
        listener = await _listener()  #195 (line in Coconut source)
        server = await async_(acidServer_(skipAuthenticationCheck, listener, acid))  #196 (line in Coconut source)
        port = await socketPort(listener)  #197 (line in Coconut source)
        remote = await processRemoteState(connecting(port), Total(0))  #198 (line in Coconut source)
        n = await query(remote, total())  #199 (line in Coconut source)
        connections = len(sockets)  #200 (line in Coconut source)
        await closeAcidState(remote)  #201 (line in Coconut source)
        await cancel(server)  #202 (line in Coconut source)
        await close(listener)  #203 (line in Coconut source)
        return IO.__pure__((n, connections))  #204 (line in Coconut source)


    assert unIO(losing()) == (7, 2)  #206 (line in Coconut source)

    @do  #208 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #209 (line in Coconut source)
    async def silent_server() -> IO[T.Any]:  #209 (line in Coconut source)
        listener = await _listener()  #210 (line in Coconut source)
        port = await socketPort(listener)  #211 (line in Coconut source)
        remote = await processRemoteState(connecting(port), Total(0))  #212 (line in Coconut source)
        return ((  #213 (line in Coconut source)
            finally_)(  #215 (line in Coconut source)
            ((finally_)(update(remote, add(1)), closeAcidState(remote))),  #214 (line in Coconut source)
            close(listener)))  #215 (line in Coconut source)


    assert (isinstance)(raised(lambda: unIO(silent_server())), RemoteConnectionError)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_connection_that_is_lost)  #175 (line in Coconut source)
