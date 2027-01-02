#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5e98a242

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/theater.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A theater that sells tickets with Cloud Haskell's managed processes: a box
office, which knows who has which seat, and a printer, whose paper gets stuck
now and then. A supervisor starts it again when it does, and customers who
didn't get their ticket ask for it once more.

    python -m prelude.examples.theater 4 Ada Alan Grace Kurt Emmy
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import sys  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude import do  #13 (line in Coconut source)
from prelude import either  #13 (line in Coconut source)
from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import mapM  #13 (line in Coconut source)
from prelude import mapM_  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import putStrLn  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import Unit  #13 (line in Coconut source)
from prelude import unIO  #13 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #14 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #14 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import async_  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import task  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import wait  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import Registered  #17 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #18 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import milliSeconds  #18 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import seconds  #18 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import sleep  #21 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import condition  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleCall  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import handleCallIf  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import haltNoReply_  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import InitOk  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import ProcessDefinition  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import reject  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import reply  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import safeCall  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import serve  #22 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import closeLocalNode  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import initRemoteTable  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import newLocalNode  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import runProcess  #34 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import ChildSpec  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import limit  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import LocalName  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import maxRestarts  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import RestartOne  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import RightToLeft  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import SequentialShutdown  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import shutdownAndWait  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import start  #37 (line in Coconut source)
from prelude.Control.Distributed.Process.Supervisor import statistics  #37 (line in Coconut source)
from prelude.Control.Exception import finally_  #49 (line in Coconut source)
from prelude.Data.IORef import newIORef  #50 (line in Coconut source)
from prelude.Data.IORef import readIORef  #50 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #50 (line in Coconut source)
from prelude.Network.Transport.InMemory import createTransport  #51 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    Seats = _coconut.TypeAliasType("Seats", 'T.Mapping[str, int]')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    Seats = _coconut_type_alias('Seats', 'T.Mapping[str, int]', _coconut.globals())  #53 (line in Coconut source)


class Reserve(_coconut.NamedTuple("Reserve", [("name", 'str')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('name',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        name: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #55 (line in Coconut source)
class Ticket(_coconut.NamedTuple("Ticket", [("name", 'str'), ("seat", 'int')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('name', 'seat')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        name: str  #56 (line in Coconut source)
        seat: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, seat,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'seat'))  #56 (line in Coconut source)


# The servers, which are descriptions of what they do with each message:


@_coconut_tco  #62 (line in Coconut source)
def office(size: int) -> ProcessDefinition[Seats]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(ProcessDefinition)(apiHandlers=[  #62 (line in Coconut source)
        handleCallIf(  #63 (line in Coconut source)
            Reserve,  #64 (line in Coconut source)
            condition(lambda seats, order: len(seats) >= size and order.name not in seats),  #65 (line in Coconut source)
            lambda seats, _: reject(seats, "sold out")),  #66 (line in Coconut source)
        handleCall(Reserve, lambda seats, order: reply(  #68 (line in Coconut source)
            seats.get(order.name, len(seats) + 1),  #69 (line in Coconut source)
            {order.name: len(seats) + 1, **seats}))])  #70 (line in Coconut source)


#: how many tickets the printer can print before its paper gets stuck
if not TYPE_CHECKING: _coconut_lazy_annotate_def(office)  #62 (line in Coconut source)


ENDURANCE = 2  #76 (line in Coconut source)

printer: ProcessDefinition[int] = ProcessDefinition(apiHandlers=[  #78 (line in Coconut source)
    handleCallIf(  #79 (line in Coconut source)
        Ticket,  #80 (line in Coconut source)
        condition(lambda printed, _: printed >= ENDURANCE),  #81 (line in Coconut source)
        lambda _, _t: haltNoReply_(ExitOther("the paper is stuck"))),  #82 (line in Coconut source)
    handleCall(Ticket, lambda printed, ticket: reply(  #84 (line in Coconut source)
        f"[ {ticket.name}: seat {ticket.seat} ]", printed + 1))])  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@remotable  #90 (line in Coconut source)
@_coconut_tco  #91 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
def run_office(size: int) -> Process[Unit]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(serve)({}, lambda seats: Process.__pure__(InitOk(seats, Infinity())), office(size))  #92 (line in Coconut source)



@remotable  #95 (line in Coconut source)
@_coconut_tco  #96 (line in Coconut source)
@_coconut_lazy_annotated  #96 (line in Coconut source)
def run_printer() -> Process[Unit]:  #96 (line in Coconut source)
    return _coconut_tail_call_of(serve)(0, lambda printed: Process.__pure__(InitOk(printed, Infinity())), printer)  #97 (line in Coconut source)


# The customers:



if TYPE_CHECKING:  #103 (line in Coconut source)
    def excuse(why: ExitReason) -> str:  #103 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExitOther, 'ExitOther', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut.isinstance(why, ExitOther):  #105 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(ExitOther)(why))[0]  #105 (line in Coconut source)
            return reason  #105 (line in Coconut source)
        return "nobody's there"  #106 (line in Coconut source)


else:  #103 (line in Coconut source)
    @_coconut_match_params('1 why', {"why": 'ExitReason', "return": 'str'})  #103 (line in Coconut source)
    def excuse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ExitOther if TYPE_CHECKING or _coconut_type(ExitOther) is _coconut_type else _coconut_checkable(ExitOther)):  #105 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ExitOther, 'ExitOther', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_1[0]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #105 (line in Coconut source)
                        _coconut_match_check_0 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ExitOther, 'ExitOther', 1, ())  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #105 (line in Coconut source)

                return reason  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)

                return "nobody's there"  #106 (line in Coconut source)



        if not _coconut_match_check_0:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def excuse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #103 (line in Coconut source)




@do  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
async def buy(name: str) -> Process[str]:  #110 (line in Coconut source)
    seat = await safeCall(int, Registered("office"), Reserve(name))  #111 (line in Coconut source)
    return either(  #112 (line in Coconut source)
        lambda why: pure(f"{name} goes home: {excuse(why)}"),  #113 (line in Coconut source)
        lambda n: printed(Ticket(name, n)),  #114 (line in Coconut source)
        seat)  #115 (line in Coconut source)



@do  #119 (line in Coconut source)
@_coconut_lazy_annotated  #120 (line in Coconut source)
async def printed(ticket: Ticket) -> Process[str]:  #120 (line in Coconut source)
    """Ask for a ticket until there is one."""  #121 (line in Coconut source)
    paper = await safeCall(str, Registered("printer"), ticket)  #122 (line in Coconut source)
    if (isinstance)(paper, Right):  #123 (line in Coconut source)
        return pure(paper.x)  #124 (line in Coconut source)
    await sleep(milliSeconds(5))  #125 (line in Coconut source)
    return printed(ticket)  #126 (line in Coconut source)



@do  #129 (line in Coconut source)
@_coconut_lazy_annotated  #130 (line in Coconut source)
async def evening(size: int, names: _coconut.typing.Sequence[str]) -> Process[(_coconut.typing.Tuple[T.List[str], int])]:  #130 (line in Coconut source)
    """What everybody gets, and how many times something had to be started again."""  #131 (line in Coconut source)
    supervisor = await start(  #132 (line in Coconut source)
        RestartOne(limit(maxRestarts(100), seconds(1))), SequentialShutdown(RightToLeft()), [  #133 (line in Coconut source)
            ChildSpec(  #134 (line in Coconut source)
                "office",  #135 (line in Coconut source)
                mkClosure(run_office)(size),  #136 (line in Coconut source)
                childRegName=Just(LocalName("office"))),  #137 (line in Coconut source)
            ChildSpec(  #139 (line in Coconut source)
                "printer",  #140 (line in Coconut source)
                mkClosure(run_printer)(),  #141 (line in Coconut source)
                childRegName=Just(LocalName("printer")))])  #142 (line in Coconut source)
    # (which answers once it has started them both)
    await statistics(supervisor)  #147 (line in Coconut source)
    customers = await mapM(lambda name: async_(task(buy(name))), names)  #148 (line in Coconut source)
    results: T.Any = await mapM(wait, customers)  #149 (line in Coconut source)
    stats = await statistics(supervisor)  #150 (line in Coconut source)
    await shutdownAndWait(supervisor)  #151 (line in Coconut source)
    return pure(([result.x for result in results], stats.totalRestarts))  #152 (line in Coconut source)



@do  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
async def on_a_node(proc: Process[T.Any]) -> IO[T.Any]:  #156 (line in Coconut source)
    transport = await createTransport  #157 (line in Coconut source)
    node = await newLocalNode(transport, initRemoteTable)  #158 (line in Coconut source)
    result = await newIORef(T.cast(T.Any, None))  #159 (line in Coconut source)
    await (  #160 (line in Coconut source)
        (finally_)(  #163 (line in Coconut source)
        (finally_)(  #162 (line in Coconut source)
        runProcess(node, proc.__bind__(lambda x: liftIO(writeIORef(result, x)))),  #161 (line in Coconut source)
        closeLocalNode(node)),  #162 (line in Coconut source)
        transport.closeTransport))  #163 (line in Coconut source)
    return readIORef(result)  #165 (line in Coconut source)



@do  #168 (line in Coconut source)
@_coconut_lazy_annotated  #169 (line in Coconut source)
async def main(size: int, names: _coconut.typing.Sequence[str]) -> IO[Unit]:  #169 (line in Coconut source)
    papers, repairs = await on_a_node(evening(size, names))  #170 (line in Coconut source)
    await mapM_(putStrLn, papers)  #171 (line in Coconut source)
    return putStrLn(f"(the printer was repaired {repairs} times)")  #172 (line in Coconut source)



if __name__ == "__main__":  #175 (line in Coconut source)
    _coconut_case_match_to_0 = sys.argv[1:]  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #177 (line in Coconut source)
        _coconut_match_set_name_size = _coconut.unmatched  #177 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #177 (line in Coconut source)
        size = _coconut.unmatched  #177 (line in Coconut source)
        names = _coconut.unmatched  #177 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #177 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_case_match_to_0[0]  #177 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.list(_coconut_case_match_to_0)[1:]  #177 (line in Coconut source)
        _coconut_match_set_name_names = _coconut_match_temp_2  #177 (line in Coconut source)
        _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0:  #177 (line in Coconut source)
        size = _coconut_match_set_name_size  #177 (line in Coconut source)
        names = _coconut_match_set_name_names  #177 (line in Coconut source)
    if _coconut_case_match_check_0 and not (names):  #177 (line in Coconut source)
        _coconut_case_match_check_0 = False  #177 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #177 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [size] + names\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            assert names  #177 (line in Coconut source)
        unIO(main(int(size), names))  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        sys.exit("usage: theater SEATS NAME...")  #180 (line in Coconut source)
