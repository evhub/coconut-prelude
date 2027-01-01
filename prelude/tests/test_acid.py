#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e3c0a39

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_acid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Data.Acid (some are the acid-state package's own)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os  #3 (line in Coconut source)
import threading  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import ErrorCall  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently_  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #16 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import gets  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #17 (line in Coconut source)
from prelude.Data.Acid import AcidState  #18 (line in Coconut source)
from prelude.Data.Acid import Query  #18 (line in Coconut source)
from prelude.Data.Acid import Update  #18 (line in Coconut source)
from prelude.Data.Acid import acidEvent  #18 (line in Coconut source)
from prelude.Data.Acid import closeAcidState  #18 (line in Coconut source)
from prelude.Data.Acid import createArchive  #18 (line in Coconut source)
from prelude.Data.Acid import createCheckpoint  #18 (line in Coconut source)
from prelude.Data.Acid import liftQuery  #18 (line in Coconut source)
from prelude.Data.Acid import openLocalState  #18 (line in Coconut source)
from prelude.Data.Acid import openLocalStateFrom  #18 (line in Coconut source)
from prelude.Data.Acid import query  #18 (line in Coconut source)
from prelude.Data.Acid import update  #18 (line in Coconut source)
from prelude.Data.Acid.Advanced import Archiver  #32 (line in Coconut source)
from prelude.Data.Acid.Advanced import acidEventAs  #32 (line in Coconut source)
from prelude.Data.Acid.Advanced import defaultArchiver  #32 (line in Coconut source)
from prelude.Data.Acid.Advanced import groupUpdates  #32 (line in Coconut source)
from prelude.Data.Acid.Advanced import scheduleUpdate  #32 (line in Coconut source)
from prelude.Data.Acid.Advanced import update_  #32 (line in Coconut source)
from prelude.Data.Acid.Abstract import queryCold  #35 (line in Coconut source)
from prelude.Data.Acid.Abstract import scheduleColdUpdate  #35 (line in Coconut source)
from prelude.Data.Acid.Archive import Entries  #36 (line in Coconut source)
from prelude.Data.Acid.Archive import entriesToList  #36 (line in Coconut source)
from prelude.Data.Acid.Archive import packEntries  #36 (line in Coconut source)
from prelude.Data.Acid.Archive import readEntries  #36 (line in Coconut source)
from prelude.Data.Acid.CRC import crc16  #37 (line in Coconut source)
from prelude.Data.Acid.Local import StateIsLocked  #38 (line in Coconut source)
from prelude.Data.Acid.Local import createCheckpointAndClose  #38 (line in Coconut source)
from prelude.Data.Acid.Local import defaultSerialisationLayer  #38 (line in Coconut source)
from prelude.Data.Acid.Local import mkCheckpointsLogKey  #38 (line in Coconut source)
from prelude.Data.Acid.Local import mkEventsLogKey  #38 (line in Coconut source)
from prelude.Data.Acid.Local import openLocalStateWithSerialiser  #38 (line in Coconut source)
from prelude.Data.Acid.Local import prepareLocalStateFrom  #38 (line in Coconut source)
from prelude.Data.Acid.Log import askCurrentEntryId  #47 (line in Coconut source)
from prelude.Data.Acid.Log import closeFileLog  #47 (line in Coconut source)
from prelude.Data.Acid.Log import findLogFiles  #47 (line in Coconut source)
from prelude.Data.Acid.Log import newestEntry  #47 (line in Coconut source)
from prelude.Data.Acid.Log import openFileLog  #47 (line in Coconut source)
from prelude.Data.Acid.Log import rollbackTo  #47 (line in Coconut source)
from prelude.Data.Acid.Log import rollbackWhile  #47 (line in Coconut source)
from prelude.Data.Acid.Memory import openMemoryState  #56 (line in Coconut source)
from prelude.Data.Acid.Repair import repairCheckpoints  #57 (line in Coconut source)
from prelude.Data.Acid.Repair import repairEvents  #57 (line in Coconut source)
import prelude.Data.Acid.Memory.Pure as Pure  #58 (line in Coconut source)
from prelude.Data.SafeCopy import deriveSafeCopy  #59 (line in Coconut source)
from prelude.Data.SafeCopy import extension  #59 (line in Coconut source)
from prelude.Data.SafeCopy import safePut  #59 (line in Coconut source)
from prelude.Data.Serialize import runPut  #60 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)


class Counter(_coconut.NamedTuple("Counter", [("n", 'int')])):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('n',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        n: int  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #64 (line in Coconut source)


@acidEvent  #67 (line in Coconut source)
@do  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
async def increment(by: int=1) -> Update[Counter, int]:  #69 (line in Coconut source)
    before = await get  #70 (line in Coconut source)
    await put(Counter(before.n + by))  #71 (line in Coconut source)
    return gets(((lambda _coconut_obj: _coconut_obj.n) if TYPE_CHECKING else _coconut.operator.attrgetter("n")))  #72 (line in Coconut source)



@acidEvent  #75 (line in Coconut source)
@_coconut_tco  #76 (line in Coconut source)
@_coconut_lazy_annotated  #76 (line in Coconut source)
def current() -> Query[Counter, int]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(Query)(asks(((lambda _coconut_obj: _coconut_obj.n) if TYPE_CHECKING else _coconut.operator.attrgetter("n"))))  #76 (line in Coconut source)


@acidEvent  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
def breaking() -> Update[Counter, Unit]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(Update)(modify(lambda s: Counter(s.n // 0)))  #79 (line in Coconut source)



@acidEvent  #82 (line in Coconut source)
@do  #83 (line in Coconut source)
@_coconut_lazy_annotated  #84 (line in Coconut source)
async def twice(by: int) -> Update[Counter, int]:  #84 (line in Coconut source)
    """Events can use others, and queries."""  #85 (line in Coconut source)
    await increment(by)  #86 (line in Coconut source)
    await increment(by)  #87 (line in Coconut source)
    return liftQuery(current())  #88 (line in Coconut source)



@pytest.fixture(autouse=True)  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
def no_threads_left() -> T.Iterator[None]:  #92 (line in Coconut source)
    """Everything that writes a log stops when it's closed, or couldn't be opened."""  #93 (line in Coconut source)
    before = set(threading.enumerate())  #94 (line in Coconut source)
    yield  #95 (line in Coconut source)
    new = [t for t in threading.enumerate() if t not in before]  #96 (line in Coconut source)
    consume((t.join(5) for t in new))  #97 (line in Coconut source)
    assert not any((t.is_alive() for t in new))  #98 (line in Coconut source)



@_coconut_tco  #101 (line in Coconut source)
def opened(directory: T.Any, initial: int=0) -> AcidState[Counter]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(openLocalStateFrom(str(directory), Counter(initial)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opened)  #101 (line in Coconut source)


def value_in(directory: T.Any) -> int:  #105 (line in Coconut source)
    acid = opened(directory)  #106 (line in Coconut source)
    n = unIO(query(acid, current()))  #107 (line in Coconut source)
    unIO(closeAcidState(acid))  #108 (line in Coconut source)
    return n  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value_in)  #105 (line in Coconut source)


def test_a_state_is_still_there_later(tmp_path: T.Any) -> None:  #112 (line in Coconut source)
    acid = opened(tmp_path)  #113 (line in Coconut source)
    assert unIO(query(acid, current())) == 0  #114 (line in Coconut source)
    assert unIO(update(acid, increment())) == 1  #115 (line in Coconut source)
    assert unIO(update(acid, increment(by=5))) == 6  #116 (line in Coconut source)
    assert unIO(update(acid, twice(2))) == 10  #117 (line in Coconut source)
    assert unIO(query(acid, current())) == 10  #118 (line in Coconut source)
    unIO(closeAcidState(acid))  #119 (line in Coconut source)
    assert value_in(tmp_path) == 10  #120 (line in Coconut source)
    # and if it isn't closed (but what holds the lock has gone)
    again = opened(tmp_path)  #122 (line in Coconut source)
    assert unIO(update(again, increment())) == 11  #123 (line in Coconut source)
    unIO(((lambda lock: IO(lambda: lock._release())))(again.acidSubState.localLock))  #124 (line in Coconut source)
    assert value_in(tmp_path) == 11  #125 (line in Coconut source)
    unIO(killThread(again.acidSubState.localEvents.logThread))  #126 (line in Coconut source)
    unIO(killThread(again.acidSubState.localCheckpoints.logThread))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_state_is_still_there_later)  #112 (line in Coconut source)


def test_an_update_that_fails(tmp_path: T.Any) -> None:  #130 (line in Coconut source)
    acid = opened(tmp_path)  #131 (line in Coconut source)
    unIO(update(acid, increment()))  #132 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(update(acid, breaking()))), ZeroDivisionError)  #133 (line in Coconut source)
    assert unIO(update(acid, increment())) == 2  #134 (line in Coconut source)
    unIO(closeAcidState(acid))  #135 (line in Coconut source)
    assert value_in(tmp_path) == 2  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_update_that_fails)  #130 (line in Coconut source)


def test_only_events_can_be_done(tmp_path: T.Any) -> None:  #139 (line in Coconut source)
    acid = opened(tmp_path)  #140 (line in Coconut source)
    plain: Update[Counter, Unit] = Update(modify(lambda s: Counter(s.n + 1)))  #141 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(update(acid, plain))), TypeError)  #142 (line in Coconut source)
    assert ((_coconut.isinstance)(  #143 (line in Coconut source)
        raised(lambda: unIO(update(acid, increment().__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))),  #144 (line in Coconut source)
        TypeError))  #145 (line in Coconut source)
    assert ((_coconut.isinstance)(  #147 (line in Coconut source)
        raised(lambda: unIO(update(acid, T.cast(T.Any, current())))), TypeError))  #148 (line in Coconut source)
    with pytest.raises(TypeError, match="annotated"):  #150 (line in Coconut source)
        def _coconut_lambda_0(x: int) -> int:  #151 (line in Coconut source)
            return x  #151 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  #151 (line in Coconut source)

        # another state's events

        acidEvent(_coconut_lambda_0)  #151 (line in Coconut source)

    assert (  #153 (line in Coconut source)
        (isinstance)(  #155 (line in Coconut source)
        raised(lambda: unIO(update(acid, T.cast(T.Any, insertKey("a", "b"))))),  #154 (line in Coconut source)
        ErrorCall))  #155 (line in Coconut source)
    unIO(closeAcidState(acid))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_only_events_can_be_done)  #139 (line in Coconut source)


def test_closing(tmp_path: T.Any) -> None:  #160 (line in Coconut source)
    acid = opened(tmp_path)  #161 (line in Coconut source)
    unIO(closeAcidState(acid))  #162 (line in Coconut source)
    assert "Core closed" in str(raised(lambda: unIO(update(acid, increment()))))  #163 (line in Coconut source)
    assert "Core closed" in str(raised(lambda: unIO(closeAcidState(acid))))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closing)  #160 (line in Coconut source)


def test_the_state_is_locked(tmp_path: T.Any) -> None:  #167 (line in Coconut source)
    acid = opened(tmp_path)  #168 (line in Coconut source)
    assert (isinstance)(raised(lambda: opened(tmp_path)), StateIsLocked)  #169 (line in Coconut source)
    unIO(closeAcidState(acid))  #170 (line in Coconut source)
    assert value_in(tmp_path) == 0  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_state_is_locked)  #167 (line in Coconut source)


def test_many_threads(tmp_path: T.Any) -> None:  #174 (line in Coconut source)
    acid = opened(tmp_path)  #175 (line in Coconut source)
    unIO(forConcurrently_(range(8), lambda _: groupUpdates(acid, [increment(),] * 25)))  #176 (line in Coconut source)
    assert unIO(query(acid, current())) == 200  #177 (line in Coconut source)
    unIO(closeAcidState(acid))  #178 (line in Coconut source)
    assert value_in(tmp_path) == 200  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_threads)  #174 (line in Coconut source)


def test_scheduling(tmp_path: T.Any) -> None:  #182 (line in Coconut source)
    @do  #183 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AcidState": lambda: not TYPE_CHECKING and AcidState, "Counter": lambda: not TYPE_CHECKING and Counter, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #184 (line in Coconut source)
    async def scheduling(acid: AcidState[Counter]) -> IO[T.List[int]]:  #184 (line in Coconut source)
        first = await scheduleUpdate(acid, increment())  #185 (line in Coconut source)
        second = await scheduleUpdate(acid, increment())  #186 (line in Coconut source)
        b = await takeMVar(second)  #187 (line in Coconut source)
        a = await takeMVar(first)  #188 (line in Coconut source)
        c = await update_(acid, increment())  #189 (line in Coconut source)
        return IO.__pure__([a, b, c])  #190 (line in Coconut source)


    acid = opened(tmp_path)  #192 (line in Coconut source)
    assert unIO(scheduling(acid)) == [1, 2, 3]  #193 (line in Coconut source)
    unIO(groupUpdates(acid, []))  #194 (line in Coconut source)
    unIO(closeAcidState(acid))  #195 (line in Coconut source)


# Checkpoints:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scheduling)  #182 (line in Coconut source)


def checkpoints(directory: T.Any) -> int:  #201 (line in Coconut source)
    log = unIO(  #202 (line in Coconut source)
        openFileLog(  #203 (line in Coconut source)
            mkCheckpointsLogKey(str(directory), defaultSerialisationLayer(Counter))))  #204 (line in Coconut source)
    n = unIO(askCurrentEntryId(log))  #207 (line in Coconut source)
    unIO(closeFileLog(log))  #208 (line in Coconut source)
    return n  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkpoints)  #201 (line in Coconut source)


def written_by(directory: T.Any, action: _coconut.typing.Callable[[AcidState[Counter]], IO[T.Any]]) -> int:  #212 (line in Coconut source)
    """How many checkpoints an action and createCheckpointAndClose write."""  #213 (line in Coconut source)
    before = checkpoints(directory)  #214 (line in Coconut source)
    acid = opened(directory)  #215 (line in Coconut source)
    unIO(action(acid))  #216 (line in Coconut source)
    unIO(createCheckpointAndClose(acid))  #217 (line in Coconut source)
    return checkpoints(directory) - before  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(written_by)  #212 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _increment(acid: AcidState[Counter]) -> IO[T.Any]:  #221 (line in Coconut source)
    return _coconut_tail_call_of(update)(acid, increment())  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increment)  #221 (line in Coconut source)


def test_a_checkpoint_when_closing(tmp_path: T.Any) -> None:  #224 (line in Coconut source)
    """As in acid-state's CheckpointSpec."""  #225 (line in Coconut source)
    new = [str(tmp_path / str(i)) for i in range(6)]  #226 (line in Coconut source)
    # when there were events, or not
    assert written_by(new[0], _increment) == 1  #228 (line in Coconut source)
    assert value_in(new[0]) == 1  #229 (line in Coconut source)
    assert written_by(new[1], lambda _: IO.__pure__(())) == 1  #230 (line in Coconut source)
    reopened = opened(new[1], 42)  #231 (line in Coconut source)
    assert unIO(query(reopened, current())) == 0  #232 (line in Coconut source)
    unIO(closeAcidState(reopened))  #233 (line in Coconut source)
    # the one that was read is written again, since it may have an old version
    assert written_by(new[0], lambda _: IO.__pure__(())) == 1  #235 (line in Coconut source)
    assert value_in(new[0]) == 1  #236 (line in Coconut source)
    # but there's none right after createCheckpoint
    assert written_by(new[2], lambda acid: (seq)(_increment(acid), createCheckpoint(acid))) == 1  #238 (line in Coconut source)
    assert value_in(new[2]) == 1  #239 (line in Coconut source)
    assert written_by(  #240 (line in Coconut source)
        new[3],  #241 (line in Coconut source)
        lambda acid: (seq)((seq)(_increment(acid), createCheckpoint(acid)), createCheckpoint(  #242 (line in Coconut source)
            acid))  #243 (line in Coconut source)
        ) == 2  #245 (line in Coconut source)
    assert written_by(  #246 (line in Coconut source)
        new[4],  #247 (line in Coconut source)
        lambda acid: (seq)((seq)(_increment(acid), createCheckpoint(acid)), _increment(acid))  #248 (line in Coconut source)
        ) == 2  #249 (line in Coconut source)
    assert value_in(new[4]) == 2  #250 (line in Coconut source)
    assert [  #251 (line in Coconut source)
        written_by(new[5], lambda acid: (seq)(_increment(acid), createCheckpoint(acid)))  #252 (line in Coconut source)
        for _ in range(3)  #253 (line in Coconut source)
        ] == [1, 1, 1]  #254 (line in Coconut source)
    assert value_in(new[5]) == 3  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_checkpoint_when_closing)  #224 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def seq(a: IO[T.Any], b: IO[T.Any]) -> IO[T.Any]:  #258 (line in Coconut source)
    return _coconut_tail_call_of(a.__bind__)(lambda _: b)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #258 (line in Coconut source)


def test_archives(tmp_path: T.Any) -> None:  #261 (line in Coconut source)
    acid = opened(tmp_path)  #262 (line in Coconut source)
    unIO(mapM_(lambda _: update(acid, increment()), range(3)))  #263 (line in Coconut source)
    unIO(createArchive(acid))  #264 (line in Coconut source)
    assert not (tmp_path / "Archive").exists()  # (there's no checkpoint)  #265 (line in Coconut source)
    unIO(createCheckpoint(acid))  #266 (line in Coconut source)
    unIO(update(acid, increment()))  #267 (line in Coconut source)
    unIO(createArchive(acid))  #268 (line in Coconut source)
    archived = sorted(os.listdir(tmp_path / "Archive"))  #269 (line in Coconut source)
    assert "events-0000000000.log" in archived, TYPE_CHECKING or _coconut_assert_msg('"events-0000000000.log" in archived', 'archived', archived)  #270 (line in Coconut source)
    assert "events-0000000003.log" not in archived, TYPE_CHECKING or _coconut_assert_msg('"events-0000000003.log" not in archived', 'archived', archived)  #271 (line in Coconut source)
    unIO(closeAcidState(acid))  #272 (line in Coconut source)
    assert value_in(tmp_path) == 4  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_archives)  #261 (line in Coconut source)


def test_preparing(tmp_path: T.Any) -> None:  #276 (line in Coconut source)
    acid = opened(tmp_path)  #277 (line in Coconut source)
    unIO(update(acid, increment()))  #278 (line in Coconut source)
    unIO(createCheckpoint(acid))  #279 (line in Coconut source)
    ready = unIO(prepareLocalStateFrom(str(tmp_path), Counter(0)))  #280 (line in Coconut source)
    unIO(update(acid, increment()))  #281 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(ready)), StateIsLocked)  #282 (line in Coconut source)
    unIO(closeAcidState(acid))  #283 (line in Coconut source)
    after = unIO(ready)  #284 (line in Coconut source)
    assert unIO(query(after, current())) == 2  #285 (line in Coconut source)
    unIO(closeAcidState(after))  #286 (line in Coconut source)


# A state with a version:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_preparing)  #276 (line in Coconut source)


class KeyValue_v0(_coconut.NamedTuple("KeyValue_v0", [("store", 'T.List[(_coconut.typing.Tuple[str, str])]')])):  #292 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('store',)  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        store: T.List[(_coconut.typing.Tuple[str, str])]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (store,) = _coconut.data_field_getters(1)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('store',))  #292 (line in Coconut source)

@deriveSafeCopy(1, extension(KeyValue_v0, lambda old: KeyValue(frozendict(old.store))))  #294 (line in Coconut source)
class KeyValue(_coconut.NamedTuple("KeyValue", [("store", 'T.Mapping[str, str]')])):  #295 (line in Coconut source)
    __slots__ = ()  #295 (line in Coconut source)
    _coconut_is_data = True  #295 (line in Coconut source)
    __match_args__ = ('store',)  #295 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #295 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #295 (line in Coconut source)
    def __eq__(self, other):  #295 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #295 (line in Coconut source)
    def __hash__(self):  #295 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #295 (line in Coconut source)
    if not TYPE_CHECKING:  #295 (line in Coconut source)
        store: T.Mapping[str, str]  #295 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #295 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #295 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #295 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #295 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #295 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (store,) = _coconut.data_field_getters(1)  #295 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #295 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('store',))  #295 (line in Coconut source)


@acidEvent  #298 (line in Coconut source)
@do  #299 (line in Coconut source)
@_coconut_lazy_annotated  #300 (line in Coconut source)
async def insertKey(key: str, value: str) -> Update[KeyValue, Unit]:  #300 (line in Coconut source)
    kv = await get  #301 (line in Coconut source)
    return put(KeyValue(_coconut_frozendict({**kv.store, key: value})))  #302 (line in Coconut source)



@acidEvent  #305 (line in Coconut source)
@_coconut_tco  #306 (line in Coconut source)
@_coconut_lazy_annotated  #306 (line in Coconut source)
def lookupKey(key: str) -> Query[KeyValue, Maybe[str]]:  #306 (line in Coconut source)
    return _coconut_tail_call_of(Query)(  #306 (line in Coconut source)
        asks(lambda kv: Just(kv.store[key]) if key in kv.store else nothing))  #307 (line in Coconut source)



@acidEventAs("Main.InsertOld")  #311 (line in Coconut source)
@_coconut_tco  #312 (line in Coconut source)
@_coconut_lazy_annotated  #312 (line in Coconut source)
def insertOld(key: str) -> Update[KeyValue_v0, Unit]:  #312 (line in Coconut source)
    return _coconut_tail_call_of(Update)(modify(lambda kv: KeyValue_v0([(key, "old"), *kv.store])))  #313 (line in Coconut source)



def test_migrating_a_state(tmp_path: T.Any) -> None:  #316 (line in Coconut source)
    old = unIO(openLocalStateFrom(str(tmp_path), KeyValue_v0([])))  #317 (line in Coconut source)
    unIO(update(old, insertOld("a")))  #318 (line in Coconut source)
    unIO(createCheckpointAndClose(old))  #319 (line in Coconut source)
    acid = unIO(openLocalStateFrom(str(tmp_path), KeyValue(_coconut_frozendict())))  #320 (line in Coconut source)
    assert unIO(query(acid, lookupKey("a"))) == Just("old")  #321 (line in Coconut source)
    unIO(update(acid, insertKey("b", "new")))  #322 (line in Coconut source)
    assert unIO(query(acid, lookupKey("b"))) == Just("new")  #323 (line in Coconut source)
    assert unIO(query(acid, lookupKey("c"))) == nothing  #324 (line in Coconut source)
    unIO(closeAcidState(acid))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_migrating_a_state)  #316 (line in Coconut source)


def test_an_event_that_is_gone(tmp_path: T.Any) -> None:  #328 (line in Coconut source)
    old = unIO(openLocalStateFrom(str(tmp_path), KeyValue_v0([])))  #329 (line in Coconut source)
    unIO(update(old, insertOld("a")))  #330 (line in Coconut source)
    unIO(closeAcidState(old))  #331 (line in Coconut source)
    # there's no checkpoint, so its event is needed, but it's not one of a KeyValue's
    problem = raised(lambda: unIO(openLocalStateFrom(str(tmp_path), KeyValue(_coconut_frozendict()))))  #333 (line in Coconut source)
    assert "This method is required but not available: 'Main.InsertOld'" in str(problem)  #334 (line in Coconut source)
    # that didn't leave it locked
    unIO(closeAcidState(unIO(openLocalStateFrom(str(tmp_path), KeyValue_v0([])))))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_event_that_is_gone)  #328 (line in Coconut source)


def test_events_as_bytes() -> None:  #339 (line in Coconut source)
    tag = f"{__name__}.increment"  #340 (line in Coconut source)
    arguments = bytes(4) + runPut(safePut(5, int))  #341 (line in Coconut source)
    acid = unIO(openMemoryState(Counter(1)))  #342 (line in Coconut source)
    result = unIO(scheduleColdUpdate(acid, (tag, arguments)).__bind__(takeMVar))  #343 (line in Coconut source)
    assert result == runPut(safePut(6, int))  #344 (line in Coconut source)
    assert unIO(queryCold(acid, (f"{__name__}.current", bytes(4)))) == result  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events_as_bytes)  #339 (line in Coconut source)


def test_the_default_directory(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #348 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #349 (line in Coconut source)
    acid = unIO(openLocalState(Counter(0)))  #350 (line in Coconut source)
    unIO(closeAcidState(acid))  #351 (line in Coconut source)
    assert (tmp_path / "state" / "Counter" / "events-0000000000.log").exists()  #352 (line in Coconut source)


# Without files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_default_directory)  #348 (line in Coconut source)


def test_memory() -> None:  #358 (line in Coconut source)
    acid = unIO(openMemoryState(Counter(0)))  #359 (line in Coconut source)
    assert unIO(update(acid, increment(3))) == 3  #360 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(update(acid, breaking()))), ZeroDivisionError)  #361 (line in Coconut source)
    unIO((seq)(createCheckpoint(acid), createArchive(acid)))  #362 (line in Coconut source)
    assert unIO(query(acid, current())) == 3  #363 (line in Coconut source)
    unIO(closeAcidState(acid))  #364 (line in Coconut source)
    assert "Core closed" in str(raised(lambda: unIO(update(acid, increment()))))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_memory)  #358 (line in Coconut source)


def test_pure() -> None:  #368 (line in Coconut source)
    acid = Pure.openAcidState(Counter(1))  #369 (line in Coconut source)
    after, n = Pure.update(acid, increment(4))  #370 (line in Coconut source)
    assert n == 5, TYPE_CHECKING or _coconut_assert_msg('n == 5', 'n', n)  #371 (line in Coconut source)
    assert Pure.query(Pure.update_(after, twice(1)), current()) == 7  #372 (line in Coconut source)
    assert Pure.query(acid, current()) == 1  #373 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pure)  #368 (line in Coconut source)


def test_crc16() -> None:  #379 (line in Coconut source)
    assert crc16(b"") == 0  #380 (line in Coconut source)
    assert crc16(b"123456789") == 0x906e  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_crc16)  #379 (line in Coconut source)


def test_the_format(tmp_path: T.Any) -> None:  #384 (line in Coconut source)
    """As acid-state 0.17 writes it: the size, the checksum, and a pair of ByteStrings."""  #385 (line in Coconut source)
    old = unIO(openLocalStateFrom(str(tmp_path), KeyValue_v0([])))  #386 (line in Coconut source)
    unIO(update(old, insertOld("k")))  #387 (line in Coconut source)
    unIO(closeAcidState(old))  #388 (line in Coconut source)
    text = bytes(8) + bytes(7) + b"\1k"  #389 (line in Coconut source)
    event = bytes(4) + text  #390 (line in Coconut source)
    entry = (  #391 (line in Coconut source)
        bytes(4)  #392 (line in Coconut source)
        + bytes(4) + (14).to_bytes(8, "big") + b"Main.InsertOld"  #393 (line in Coconut source)
        + bytes(4) + len(event).to_bytes(8, "big") + event)  #394 (line in Coconut source)
    assert (tmp_path / "events-0000000000.log").read_bytes() == (  #396 (line in Coconut source)
        len(entry).to_bytes(8, "little") + crc16(entry).to_bytes(2, "little") + entry)  #397 (line in Coconut source)
    assert (tmp_path / "events.version").read_text() == "0.17.0"  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_format)  #384 (line in Coconut source)


def test_archive() -> None:  #402 (line in Coconut source)
    entries = [b"", b"a", bytes(1000)]  #403 (line in Coconut source)
    packed = packEntries(entries)  #404 (line in Coconut source)
    assert readEntries(packed) == Entries(entries)  #405 (line in Coconut source)
    assert entriesToList(readEntries(packed)) == entries  #406 (line in Coconut source)
    broken = readEntries(packed[:-1])  #407 (line in Coconut source)
    assert broken.entries == entries[:2]  #408 (line in Coconut source)
    assert (isinstance)(raised(lambda: entriesToList(broken)), ErrorCall)  #409 (line in Coconut source)
    changed = readEntries(packed[:10] + packed[10:-1] + b"\1")  #410 (line in Coconut source)
    assert changed.entries == entries[:2]  #411 (line in Coconut source)
    assert readEntries(packed + b"abc").problem == Just(  #412 (line in Coconut source)
        f"Invalid entry at byte {len(packed)}")  #413 (line in Coconut source)
    many = [bytes([i % 256,]) for i in range(5000)]  #415 (line in Coconut source)
    assert entriesToList(readEntries(packEntries(many))) == many  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_archive)  #402 (line in Coconut source)


def test_repairing(tmp_path: T.Any) -> None:  #419 (line in Coconut source)
    acid = opened(tmp_path)  #420 (line in Coconut source)
    unIO(mapM_(lambda _: update(acid, increment()), range(3)))  #421 (line in Coconut source)
    unIO(createCheckpoint(acid))  #422 (line in Coconut source)
    unIO(update(acid, increment()))  #423 (line in Coconut source)
    unIO(update(acid, increment()))  #424 (line in Coconut source)
    unIO(closeAcidState(acid))  #425 (line in Coconut source)
    broken = tmp_path / "events-0000000003.log"  #426 (line in Coconut source)
    broken.write_bytes(broken.read_bytes()[:-3])  #427 (line in Coconut source)
    assert "Invalid entry" in str(raised(lambda: opened(tmp_path)))  #428 (line in Coconut source)
    unIO(repairEvents(str(tmp_path)))  #429 (line in Coconut source)
    unIO(repairCheckpoints(str(tmp_path)))  #430 (line in Coconut source)
    assert (tmp_path / "events-0000000003.log.bak").exists()  #431 (line in Coconut source)
    assert value_in(tmp_path) == 4  #432 (line in Coconut source)
    # nothing needs to be repaired now
    unIO(repairEvents(str(tmp_path)))  #434 (line in Coconut source)
    assert not (tmp_path / "events-0000000003.log.bak.1").exists()  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repairing)  #419 (line in Coconut source)


def test_rolling_back(tmp_path: T.Any) -> None:  #438 (line in Coconut source)
    acid = opened(tmp_path)  #439 (line in Coconut source)
    unIO(mapM_(lambda n: update(acid, increment(n)), [1, 2, 3, 4, 5]))  #440 (line in Coconut source)
    unIO(closeAcidState(acid))  #441 (line in Coconut source)
    key = mkEventsLogKey(str(tmp_path), defaultSerialisationLayer(Counter))  #442 (line in Coconut source)
    unIO(rollbackTo(key, 4))  #443 (line in Coconut source)
    assert value_in(tmp_path) == 10  #444 (line in Coconut source)
    is_two = lambda event: event[1].endswith(b"\2")  #445 (line in Coconut source)
    unIO(rollbackWhile(key, lambda event: not is_two(event)))  #446 (line in Coconut source)
    assert unIO(newestEntry(key)).__fmap__(is_two) == Just(True)  #447 (line in Coconut source)
    assert value_in(tmp_path) == 3  #448 (line in Coconut source)
    unIO(rollbackTo(key, 0))  #449 (line in Coconut source)
    assert unIO(findLogFiles(key)) == []  #450 (line in Coconut source)
    assert unIO(newestEntry(key)) == nothing  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rolling_back)  #438 (line in Coconut source)


def test_another_archiver(tmp_path: T.Any) -> None:  #454 (line in Coconut source)
    flipped = lambda bs: bytes((b ^ 0xff for b in bs))  #455 (line in Coconut source)
    hidden = Archiver(  #456 (line in Coconut source)
        _coconut_base_compose(defaultArchiver.archiveWrite, (flipped, 0, False)), _coconut_base_compose(flipped, (defaultArchiver.archiveRead, 0, False)))  #457 (line in Coconut source)
    layer = defaultSerialisationLayer(Counter)._replace(archiver=hidden)  #459 (line in Coconut source)
    open_hidden = openLocalStateWithSerialiser(str(tmp_path), Counter(0), layer)  #460 (line in Coconut source)
    acid = unIO(open_hidden)  #461 (line in Coconut source)
    unIO(update(acid, increment(7)))  #462 (line in Coconut source)
    unIO(createCheckpoint(acid))  #463 (line in Coconut source)
    unIO(update(acid, increment(7)))  #464 (line in Coconut source)
    unIO(closeAcidState(acid))  #465 (line in Coconut source)
    again = unIO(open_hidden)  #466 (line in Coconut source)
    assert unIO(query(again, current())) == 14  #467 (line in Coconut source)
    unIO(closeAcidState(again))  #468 (line in Coconut source)
    assert (isinstance)(raised(lambda: opened(tmp_path)), ErrorCall)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_another_archiver)  #454 (line in Coconut source)


def test_a_disk_that_fails(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #472 (line in Coconut source)
    """What wasn't written is reported to everybody who waits for it, and isn't there later."""  #473 (line in Coconut source)
    acid = opened(tmp_path)  #474 (line in Coconut source)
    unIO(update(acid, increment()))  #475 (line in Coconut source)
    working = os.fsync  #476 (line in Coconut source)

    def failing(fd: int) -> None:  #478 (line in Coconut source)
        raise OSError(28, "No space left on device")  #479 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"int": lambda: int})  #478 (line in Coconut source)


    monkeypatch.setattr(os, "fsync", failing)  #481 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(update(acid, increment()))), OSError)  #482 (line in Coconut source)
    monkeypatch.setattr(os, "fsync", working)  #483 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(update(acid, increment()))), OSError)  #484 (line in Coconut source)
    assert unIO(query(acid, current())) == 1  #485 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(closeAcidState(acid))), OSError)  #486 (line in Coconut source)
    assert value_in(tmp_path) == 1  #487 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_disk_that_fails)  #472 (line in Coconut source)
