#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3ee1728

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/chat.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A chat room over WebSockets (Network.WebSockets), whose list of who's there is
a transactional variable (STM), so that no two people can have the same name.

    python -m prelude.examples.chat 9160

What someone says first is their name, and everyone sees what they say after
that. In a browser's console:

    ws = new WebSocket("ws://localhost:9160"); ws.onmessage = e => console.log(e.data)
    ws.send("ann"); ws.send("hello")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #18 (line in Coconut source)
from prelude.Control.Exception import finally_  #27 (line in Coconut source)
from prelude.Control.Exception import handle  #27 (line in Coconut source)
from prelude.Control.Monad import forever  #28 (line in Coconut source)
from prelude.Network.WebSockets import Connection  #29 (line in Coconut source)
from prelude.Network.WebSockets import ConnectionException  #29 (line in Coconut source)
from prelude.Network.WebSockets import PendingConnection  #29 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #29 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #29 (line in Coconut source)
from prelude.Network.WebSockets import runServer  #29 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #29 (line in Coconut source)
from prelude.Network.WebSockets import withPingThread  #29 (line in Coconut source)
from prelude.System.Environment import getArgs  #39 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    Room = _coconut.TypeAliasType("Room", 'TVar[T.Mapping[str, Connection]]')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    Room = _coconut_type_alias('Room', 'TVar[T.Mapping[str, Connection]]', _coconut.globals())  #42 (line in Coconut source)


#: newRoom :: IO Room
newRoom: IO[Room] = newTVarIO(frozendict())  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


@do  #48 (line in Coconut source)
async def enter(room: Room, name: str, connection: Connection) -> STM[bool]:  #49 (line in Coconut source)
    """Adds someone to the room, unless their name is taken."""  #50 (line in Coconut source)
    present = await readTVar(room)  #51 (line in Coconut source)
    if name in present:  #52 (line in Coconut source)
        return pure(False)  #53 (line in Coconut source)
    await writeTVar(room, frozendict({**present, name: connection}))  #54 (line in Coconut source)
    return pure(True)  #55 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(enter)  #48 (line in Coconut source)


@do  #58 (line in Coconut source)
async def leave(room: Room, name: str) -> STM[Unit]:  #59 (line in Coconut source)
    present = await readTVar(room)  #60 (line in Coconut source)
    return writeTVar(  #61 (line in Coconut source)
        room, frozendict({other: c for other, c in present.items() if other != name}))  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(leave)  #58 (line in Coconut source)


@do  #66 (line in Coconut source)
async def tellEveryone(room: Room, text: str) -> IO[Unit]:  #67 (line in Coconut source)
    present = await readTVarIO(room)  #68 (line in Coconut source)
    # (someone whose connection is gone is about to leave)
    return mapM_(  #70 (line in Coconut source)
        lambda connection: ignoringGone(sendTextData(connection, text)), present.values())  #71 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(tellEveryone)  #66 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def ignoringGone(action: IO[Unit]) -> IO[Unit]:  #75 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def gone(err: ConnectionException) -> IO[Unit]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #76 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(gone, None, lambda: {"ConnectionException": lambda: ConnectionException, "IO": lambda: IO, "Unit": lambda: Unit})  #76 (line in Coconut source)


    return _coconut_tail_call_of(handle)(gone, action)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoringGone)  #75 (line in Coconut source)


@do  #81 (line in Coconut source)
async def talk(room: Room, name: str, connection: Connection) -> IO[Unit]:  #82 (line in Coconut source)
    present = await readTVarIO(room)  #83 (line in Coconut source)
    await sendTextData(connection, f"Here: {', '.join(sorted(present))}")  #84 (line in Coconut source)
    await tellEveryone(room, f"{name} joined")  #85 (line in Coconut source)
    return forever(  #86 (line in Coconut source)
        (bind)(  #88 (line in Coconut source)
        receiveData(str, connection),  #87 (line in Coconut source)
        (lambda text: tellEveryone(room, f"{name}: {text}"))))  #88 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk)  #81 (line in Coconut source)


@do  #92 (line in Coconut source)
async def meet(room: Room, connection: Connection) -> IO[Unit]:  #93 (line in Coconut source)
    """Asks for a name until there's one that isn't taken."""  #94 (line in Coconut source)
    name = await receiveData(str, connection)  #95 (line in Coconut source)
    joined = await atomically(enter(room, name, connection))  #96 (line in Coconut source)
    if not joined:  #97 (line in Coconut source)
        await sendTextData(connection, f"There's already a {name} here")  #98 (line in Coconut source)
        return meet(room, connection)  #99 (line in Coconut source)
    left = (seqM)(atomically(leave(room, name)), tellEveryone(room, f"{name} left"))  #100 (line in Coconut source)
    return (finally_)(ignoringGone(talk(room, name, connection)), left)  #101 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(meet)  #92 (line in Coconut source)


@do  #104 (line in Coconut source)
async def app(room: Room, pending: PendingConnection) -> IO[Unit]:  #105 (line in Coconut source)
    connection = await acceptRequest(pending)  #106 (line in Coconut source)
    # (without anything to send for a while, some networks would close the connection)
    return ignoringGone(withPingThread(connection, 30, pure(()), meet(room, connection)))  #108 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #104 (line in Coconut source)


@do  #111 (line in Coconut source)
async def main() -> IO[Unit]:  #112 (line in Coconut source)
    args = await getArgs  #113 (line in Coconut source)
    port = int(args[0]) if args else 9160  #114 (line in Coconut source)
    room = await newRoom  #115 (line in Coconut source)
    await putStrLn(f"Listening on port {port}")  #116 (line in Coconut source)
    return runServer("127.0.0.1", port, _coconut_partial(app, room))  #117 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #111 (line in Coconut source)


if __name__ == "__main__":  #120 (line in Coconut source)
    unIO(main())  #121 (line in Coconut source)
