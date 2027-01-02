#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1653be00

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Reactive/Threepenny.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reactive.Threepenny (the threepenny-gui package): events and behaviors, which
Graphics.UI.Threepenny makes user interfaces from.

    @do
    async def counter() -> IO[Unit]:
        clicks, click = await newEvent
        count = await accumB(0, clicks.__fmap__(_ => (. + 1)))
        await onChange(count, print)
        return click(())          # prints 1

An event is something that happens now and then, with a value each time, and a
behavior has a value all the time. When an event happens, everything that's
made from it does too, at once, and behaviors change after that: during an
event, a behavior still has the value from before it.

What makes a behavior or an event that remembers something (accumB, stepper,
accumE, and mapAccum) is an action, for IO as well as for monads that can do
IO. To use a behavior before it's defined, for what refer to each other (in
Haskell, with mdo), write laterB(() => behavior), or laterE(() => event).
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import liftIO  #25 (line in Coconut source)
from prelude.base.foldable import foldr  #26 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.io import unIO  #27 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Data.IORef import IORef  #29 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #29 (line in Coconut source)
from prelude.Data.IORef import newIORef  #29 (line in Coconut source)
from prelude.Data.IORef import readIORef  #29 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #29 (line in Coconut source)



#: type Handler a = a -> IO ()
#: -- what's done when an event happens
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Handler = _coconut.TypeAliasType("Handler", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Handler = _coconut_type_alias('Handler', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #37 (line in Coconut source)



# While something happens: what each event turned out to be, by its identity (so that each is only worked out once).
if TYPE_CHECKING:  #41 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", 'T.Dict[int, Maybe[T.Any]]')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', 'T.Dict[int, Maybe[T.Any]]', _coconut.globals())  #41 (line in Coconut source)


# What to do at each step, given the step, which gives an action to do when everything is known.
if TYPE_CHECKING:  #44 (line in Coconut source)
    _Watcher = _coconut.TypeAliasType("_Watcher", '_coconut.typing.Callable[[_Step], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Watcher = _coconut_type_alias('_Watcher', '_coconut.typing.Callable[[_Step], IO[T.Any]]', _coconut.globals())  #44 (line in Coconut source)



class _Source():  #47 (line in Coconut source)
    """Where events come from: its watchers are in the order that they were added."""  #48 (line in Coconut source)

    def __init__(self) -> None:  #50 (line in Coconut source)
        self.latches: IORef[T.Any] = unIO(newIORef(_no_watchers))  # NOQA (initialization)  #51 (line in Coconut source)
        self.actions: IORef[T.Any] = unIO(newIORef(_no_watchers))  # NOQA (initialization)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def add(watchers: IORef[T.Any], key: T.Any, watcher: _Watcher) -> None:  #55 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(atomicModifyIORef_(watchers, lambda known: (known | {key: watcher}, None)))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def remove(watchers: IORef[T.Any], key: T.Any) -> None:  #59 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(atomicModifyIORef_(watchers, lambda known: (_without(key, known), None)))  #60 (line in Coconut source)


    def fire(self, x: T.Any) -> None:  #62 (line in Coconut source)
        step: _Step = {id(self): Just(x)}  #63 (line in Coconut source)
        # Behaviors change first, but only once everything that depends on what they were is known:
        watching = [  #65 (line in Coconut source)
            *unIO(readIORef(self.latches)).values(),  #66 (line in Coconut source)
            *unIO(readIORef(self.actions)).values()]  #67 (line in Coconut source)
        consume(map(unIO, [watcher(step) for watcher in watching]))  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #69 (line in Coconut source)

_no_watchers: T.Any = frozendict()  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _without(key: T.Any, known: T.Any) -> T.Any:  #75 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #75 (line in Coconut source)
        ((k, v) for k, v in known.items() if k is not key))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #75 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #111 (line in Coconut source)
class Event(_coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
    """
    data Event a
    -- things that happen, each with a value
    """  #84 (line in Coconut source)

    def __init__(self, sources: _coconut.typing.Callable[[], _coconut.typing.Iterable[_Source]], occurrence: _coconut.typing.Callable[[_Step], Maybe[_coconut_typevar_A_1]]) -> None:  #86 (line in Coconut source)
        self.sources = sources  # NOQA (initialization)  #87 (line in Coconut source)
        self._occurrence = occurrence  # NOQA (initialization)  #88 (line in Coconut source)


    def at(self, step: _Step) -> Maybe[_coconut_typevar_A_1]:  #90 (line in Coconut source)
        """What this is while something is happening."""  #91 (line in Coconut source)
        known = step.get(id(self))  #92 (line in Coconut source)
        if known is not None:  #93 (line in Coconut source)
            return known  #94 (line in Coconut source)
        found = self._occurrence(step)  #95 (line in Coconut source)
        step[id(self)] = found  # NOQA (remembering it)  #96 (line in Coconut source)
        return found  #97 (line in Coconut source)


    def watch(  #99 (line in Coconut source)
        self,  #100 (line in Coconut source)
        kind: _coconut.typing.Callable[[_Source], IORef[T.Any]],  #101 (line in Coconut source)
        action: _coconut.typing.Callable[[_coconut_typevar_A_1], IO[T.Any]]) -> _coconut.typing.Callable[[],  #102 (line in Coconut source)
        None]:  #103 (line in Coconut source)
        """Do action whenever this happens, until the function that's returned is called."""  #104 (line in Coconut source)
        key = object()  #105 (line in Coconut source)
        sources = (list)({id(source): source for source in self.sources()}.values())  #106 (line in Coconut source)
        watcher = lambda step: maybe(_nothing_to_do, action, self.at(step))  #107 (line in Coconut source)
        consume(map((lambda source: source.add(kind(source), key, watcher)), sources))  #108 (line in Coconut source)
        return lambda: _stop(sources, kind, key)  #109 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Event[_coconut_typevar_B_0]:  #111 (line in Coconut source)
        return Event(  #111 (line in Coconut source)
            self.sources, lambda step: self.at(step).__fmap__(func))  #112 (line in Coconut source)


    def __repr__(self) -> str:  #115 (line in Coconut source)
        return "<Event>"  #115 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

_nothing_to_do: IO[T.Any] = IO.__pure__(None)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _stop(sources: _coconut.typing.Iterable[_Source], kind: _coconut.typing.Callable[[_Source], IORef[T.Any]], key: T.Any) -> None:  #121 (line in Coconut source)
    return _coconut_tail_call_of((const(None)))(consume(map((lambda source: source.remove(kind(source), key)), sources)))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop)  #121 (line in Coconut source)


def _new_event() -> (_coconut.typing.Tuple[Event[T.Any], Handler[T.Any]]):  #125 (line in Coconut source)
    source = _Source()  #126 (line in Coconut source)
    event = Event(lambda: [source,], _coconut.operator.methodcaller("get", id(source), nothing))  #127 (line in Coconut source)
    return event, lambda x: (_then)(IO(lambda: source.fire(x)), ())  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_event)  #125 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _then(io: IO[T.Any], x: T.Any) -> IO[T.Any]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(io.__fmap__)(const(x))  #131 (line in Coconut source)


#: newEvent :: IO (Event a, Handler a)
#: -- an event, and what makes it happen
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #131 (line in Coconut source)


newEvent: IO[(_coconut.typing.Tuple[Event[T.Any], Handler[T.Any]])] = IO(_new_event)  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)


_coconut_typevar_Name_0 = _coconut.typing.TypeVar("_coconut_typevar_Name_0", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def newEventsNamed(  #139 (line in Coconut source)
    initialize: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_Name_0, Event[T.Any], Handler[T.Any]])], IO[T.Any]]  #140 (line in Coconut source)
    ) -> IO[_coconut.typing.Callable[[_coconut_typevar_Name_0], Event[T.Any]]]:  #141 (line in Coconut source)
    """
    newEventsNamed :: Ord name => Handler (name, Event a, Handler a) -> IO (name -> Event a)
    -- an event for each name, which is only made, and given to initialize,
    --  once something is done with it
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(frozendict()).__fmap__)(lambda known: (lambda name: _named(known, initialize, name)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newEventsNamed)  #139 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _named(known: IORef[T.Any], initialize: T.Any, name: T.Any) -> Event[T.Any]:  #150 (line in Coconut source)
    def event() -> Event[T.Any]:  #151 (line in Coconut source)
        events = unIO(readIORef(known))  #152 (line in Coconut source)
        if name in events:  #153 (line in Coconut source)
            return events[name]  #154 (line in Coconut source)
        made, fire = _new_event()  #155 (line in Coconut source)
        unIO(writeIORef(known, events | {name: made}))  #156 (line in Coconut source)
        unIO(initialize((name, made, fire)))  #157 (line in Coconut source)
        return made  #158 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(event, None, lambda: {"Event": lambda: Event, "T": lambda: T})  #151 (line in Coconut source)


    return _coconut_tail_call_of(laterE)(event)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #150 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def register(event: Event[_coconut_typevar_A_2], handler: Handler[_coconut_typevar_A_2]) -> IO[IO[Unit]]:  #163 (line in Coconut source)
    """
    register :: Event a -> Handler a -> IO (IO ())
    -- do handler whenever event happens; the result stops that
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: event.watch(((lambda _coconut_obj: _coconut_obj.actions) if TYPE_CHECKING else _coconut.operator.attrgetter("actions")), handler)).__fmap__)(lambda stop: (_then)(IO(stop), ()))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(register)  #163 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #181 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #186 (line in Coconut source)
class Behavior(_coconut.typing.Generic[_coconut_typevar_A_3]):  #171 (line in Coconut source)
    """
    data Behavior a
    -- a value that changes over time: an Applicative
    """  #175 (line in Coconut source)

    def __init__(self, value: _coconut.typing.Callable[[], _coconut_typevar_A_3], changes: Event[T.Any]) -> None:  #177 (line in Coconut source)
        self.value = value  # NOQA (initialization)  #178 (line in Coconut source)
        self.changes = changes  # NOQA (initialization)  #179 (line in Coconut source)


    def __fmap__(  #181 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_1]) -> Behavior[_coconut_typevar_B_1]:  #182 (line in Coconut source)
        return Behavior(  #181 (line in Coconut source)
            lambda: func(self.value()), self.changes)  #182 (line in Coconut source)


    @staticmethod  #185 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> Behavior[_coconut_typevar_B_2]:  #186 (line in Coconut source)
        return Behavior(const(x), never)  #186 (line in Coconut source)


    def __ap__(self, other: Behavior[T.Any]) -> Behavior[T.Any]:  #188 (line in Coconut source)
        return Behavior(  #188 (line in Coconut source)
            lambda: T.cast(T.Any, self.value())(other.value()),  #189 (line in Coconut source)
            unionWith(_first, self.changes, other.changes))  #190 (line in Coconut source)


    def __repr__(self) -> str:  #193 (line in Coconut source)
        return "<Behavior>"  #193 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #193 (line in Coconut source)

def _first(x: T.Any, _: T.Any) -> T.Any:  #196 (line in Coconut source)
    return x  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #196 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def onChange(behavior: Behavior[_coconut_typevar_A_4], handler: Handler[_coconut_typevar_A_4]) -> IO[Unit]:  #199 (line in Coconut source)
    """
    onChange :: Behavior a -> Handler a -> IO ()
    -- do handler with the new value whenever behavior may have changed
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((_then))(IO(lambda: behavior.changes.watch(  #204 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.actions) if TYPE_CHECKING else _coconut.operator.attrgetter("actions")), lambda _: IO(behavior.value).__bind__(handler))), ())  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onChange)  #199 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def currentValue(behavior: Behavior[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #209 (line in Coconut source)
    """
    currentValue :: MonadIO m => Behavior a -> m a
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)(IO(behavior.value))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(currentValue)  #209 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def _lifted(io: IO[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #216 (line in Coconut source)
    """For any monad that can do IO (its type says IO, which pyright takes in a do block of another one)."""  #217 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(io)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #216 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def unsafeMapIO(func: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[_coconut_typevar_B_3]], event: Event[_coconut_typevar_A_7]) -> Event[_coconut_typevar_B_3]:  #221 (line in Coconut source)
    """
    unsafeMapIO :: (a -> IO b) -> Event a -> Event b
    -- the values from doing something when the event happens (only once each
    --  time, and not at all if nothing uses it)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(event.__fmap__)(_coconut_base_compose(func, (unIO, 0, False)))  #227 (line in Coconut source)


#: never :: Event a
#: -- an event that doesn't happen
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeMapIO)  #221 (line in Coconut source)


never: Event[T.Any] = Event(lambda: [], const(nothing))  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #235 (line in Coconut source)

def laterE(event: _coconut.typing.Callable[[], Event[_coconut_typevar_A_8]]) -> Event[_coconut_typevar_A_8]:  #235 (line in Coconut source)
    """An event that's defined further down: laterE(() => e)."""  #236 (line in Coconut source)
    return Event(lambda: event().sources(), lambda step: event().at(step))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterE)  #235 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #240 (line in Coconut source)

def laterB(behavior: _coconut.typing.Callable[[], Behavior[_coconut_typevar_A_9]]) -> Behavior[_coconut_typevar_A_9]:  #240 (line in Coconut source)
    """A behavior that's defined further down: laterB(() => b)."""  #241 (line in Coconut source)
    return Behavior(lambda: behavior().value(), laterE(lambda: behavior().changes))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(laterB)  #240 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #245 (line in Coconut source)

def filterJust(event: Event[Maybe[_coconut_typevar_A_10]]) -> Event[_coconut_typevar_A_10]:  #245 (line in Coconut source)
    """
    filterJust :: Event (Maybe a) -> Event a
    """  #248 (line in Coconut source)
    return Event(event.sources, lambda step: event.at(step).__bind__(ident))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterJust)  #245 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #252 (line in Coconut source)

def unionWith(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], _coconut_typevar_A_11], one: Event[_coconut_typevar_A_11], other: Event[_coconut_typevar_A_11]) -> Event[_coconut_typevar_A_11]:  #252 (line in Coconut source)
    """
    unionWith :: (a -> a -> a) -> Event a -> Event a -> Event a
    -- both events, with func for the values of what happens at the same time
    """  #256 (line in Coconut source)
    return Event(  #257 (line in Coconut source)
        lambda: [*one.sources(), *other.sources()],  #258 (line in Coconut source)
        lambda step: _both(func, one.at(step), other.at(step)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #252 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def _both(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: Maybe[T.Any], y: Maybe[T.Any]) -> Maybe[T.Any]:  #263 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_item_0 = x  #265 (line in Coconut source)
        _coconut_case_item_1 = y  #265 (line in Coconut source)
        if _coconut.bool():  #265 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #265 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #265 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #265 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #265 (line in Coconut source)
            return Just(func(_coconut_case_x_0, _coconut_case_y_0))  #265 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #266 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #266 (line in Coconut source)
            return Just(_coconut_case_x_1)  #266 (line in Coconut source)
        return y  #267 (line in Coconut source)


else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('2 func, x, y', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'Maybe[T.Any]', "y": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #263 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #263 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
        if not TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #263 (line in Coconut source)
        if not _coconut_match_check_0:  #265 (line in Coconut source)
            if not TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 3 else False  #265 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #265 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #265 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #265 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #265 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #265 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_3 is not None):  #265 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #265 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #265 (line in Coconut source)
                            if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                _coconut_match_check_0 = True  #265 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #265 (line in Coconut source)
                            _coconut_match_check_0 = None  #265 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #265 (line in Coconut source)
                if _coconut_match_check_0:  #265 (line in Coconut source)
                    func = _coconut_match_set_name_func  #265 (line in Coconut source)
                    x = _coconut_match_set_name_x  #265 (line in Coconut source)
                    y = _coconut_match_set_name_y  #265 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(func(x, y))  #265 (line in Coconut source)

        if not _coconut_match_check_0:  #266 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #266 (line in Coconut source)
                if _coconut_match_args_len == 3:  #266 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #266 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #266 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #266 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_0 = True  #266 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #266 (line in Coconut source)
                            _coconut_match_check_0 = None  #266 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #266 (line in Coconut source)
                if _coconut_match_check_0:  #266 (line in Coconut source)
                    x = _coconut_match_set_name_x  #266 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #267 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                y = _coconut_match_set_name_y  #267 (line in Coconut source)

                return y  #267 (line in Coconut source)



        if not _coconut_match_check_0:  #263 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #263 (line in Coconut source)




_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #270 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def apply(behavior: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_4]], event: Event[_coconut_typevar_A_12]) -> Event[_coconut_typevar_B_4]:  #270 (line in Coconut source)
    """
    apply :: Behavior (a -> b) -> Event a -> Event b
    -- the behavior's function, as it is when the event happens, of its value; also <@>
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(event.__fmap__)(lambda x: behavior.value()(x))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apply)  #270 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _coconut_op_U3c_U40_U3e(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #278 (line in Coconut source)
    """
    (<@>) :: Behavior (a -> b) -> Event a -> Event b
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(apply)(behavior, event)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40_U3e)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _coconut_op_U3c_U40(behavior: Behavior[T.Any], event: Event[T.Any]) -> Event[T.Any]:  #285 (line in Coconut source)
    """
    (<@) :: Behavior a -> Event b -> Event a
    -- the behavior's value whenever the event happens
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(event.__fmap__)(lambda _: behavior.value())  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U40)  #285 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #293 (line in Coconut source)

def _accumulate(start: _coconut_typevar_A_13, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_13], _coconut_typevar_A_13]]) -> (_coconut.typing.Tuple[Behavior[_coconut_typevar_A_13], Event[_coconut_typevar_A_13]]):  #293 (line in Coconut source)
    latch = unIO(newIORef(start))  #294 (line in Coconut source)
    changed = event.__fmap__(lambda func: func(unIO(readIORef(latch))))  #295 (line in Coconut source)
    changed.watch(((lambda _coconut_obj: _coconut_obj.latches) if TYPE_CHECKING else _coconut.operator.attrgetter("latches")), _coconut_partial(writeIORef, latch))  #296 (line in Coconut source)
    return Behavior(lambda: unIO(readIORef(latch)), changed), changed  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accumulate)  #293 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def accumB(start: _coconut_typevar_A_14, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_14], _coconut_typevar_A_14]]) -> IO[Behavior[_coconut_typevar_A_14]]:  #300 (line in Coconut source)
    """
    accumB :: MonadIO m => a -> Event (a -> a) -> m (Behavior a)
    -- a behavior that each of the event's functions changes
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)(IO(lambda: _accumulate(start, event)[0]))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumB)  #300 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def accumE(start: _coconut_typevar_A_15, event: Event[_coconut.typing.Callable[[_coconut_typevar_A_15], _coconut_typevar_A_15]]) -> IO[Event[_coconut_typevar_A_15]]:  #308 (line in Coconut source)
    """
    accumE :: MonadIO m => a -> Event (a -> a) -> m (Event a)
    -- the results of applying the event's functions one after another
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)(IO(lambda: _accumulate(start, event)[1]))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumE)  #308 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #316 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def stepper(start: _coconut_typevar_A_16, event: Event[_coconut_typevar_A_16]) -> IO[Behavior[_coconut_typevar_A_16]]:  #316 (line in Coconut source)
    """
    stepper :: MonadIO m => a -> Event a -> m (Behavior a)
    -- a behavior that has the value of what happened last
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(accumB)(start, event.__fmap__(const))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepper)  #316 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #324 (line in Coconut source)
_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #324 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def mapAccum(start: _coconut_typevar_S_0, event: Event[_coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_S_0])]]) -> IO[(_coconut.typing.Tuple[Event[_coconut_typevar_A_17], Behavior[_coconut_typevar_S_0]])]:  #324 (line in Coconut source)
    """
    mapAccum :: MonadIO m => acc -> Event (acc -> (x, acc)) -> m (Event x, Behavior acc)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_lifted)(IO(lambda: _map_accum(start, event)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #324 (line in Coconut source)


def _of_state(func: T.Any) -> T.Any:  #331 (line in Coconut source)
    return lambda state: func(state[1])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_state)  #331 (line in Coconut source)


def _map_accum(start: T.Any, event: Event[T.Any]) -> (_coconut.typing.Tuple[Event[T.Any], Behavior[T.Any]]):  #334 (line in Coconut source)
    both, changed = _accumulate((None, start), event.__fmap__(_of_state))  #335 (line in Coconut source)
    return changed.__fmap__(_coconut.operator.itemgetter((0))), both.__fmap__(_coconut.operator.itemgetter((1)))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_accum)  #334 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def filterE(keep: _coconut.typing.Callable[[_coconut_typevar_A_18], bool], event: Event[_coconut_typevar_A_18]) -> Event[_coconut_typevar_A_18]:  #339 (line in Coconut source)
    """
    filterE :: (a -> Bool) -> Event a -> Event a
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(filterJust)(event.__fmap__(lambda x: Just(x) if keep(x) else nothing))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #339 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def filterApply(keep: Behavior[_coconut.typing.Callable[[_coconut_typevar_A_19], bool]], event: Event[_coconut_typevar_A_19]) -> Event[_coconut_typevar_A_19]:  #346 (line in Coconut source)
    """
    filterApply :: Behavior (a -> Bool) -> Event a -> Event a
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(filterE)(lambda x: keep.value()(x), event)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterApply)  #346 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def whenE(when: Behavior[bool], event: Event[_coconut_typevar_A_20]) -> Event[_coconut_typevar_A_20]:  #353 (line in Coconut source)
    """
    whenE :: Behavior Bool -> Event a -> Event a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(filterE)(lambda _: when.value(), event)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenE)  #353 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #360 (line in Coconut source)

def split(event: Event[Either[_coconut_typevar_A_21, _coconut_typevar_B_5]]) -> (_coconut.typing.Tuple[Event[_coconut_typevar_A_21], Event[_coconut_typevar_B_5]]):  #360 (line in Coconut source)
    """
    split :: Event (Either a b) -> (Event a, Event b)
    """  #363 (line in Coconut source)
    return (filterJust(event.__fmap__(_left)), filterJust(event.__fmap__(_right)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #360 (line in Coconut source)


if TYPE_CHECKING:  #367 (line in Coconut source)
    _coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def _left(x: Either[_coconut_typevar_A_22, T.Any]) -> Maybe[_coconut_typevar_A_22]:  #367 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #367 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #367 (line in Coconut source)
                pass  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(x)  #367 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #369 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #369 (line in Coconut source)
            return Just(_coconut_case_x_2)  #369 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #370 (line in Coconut source)
            return nothing  #370 (line in Coconut source)


        raise _coconut.NotImplementedError  #367 (line in Coconut source)
else:  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    @_coconut_match_params('1 x')  #367 (line in Coconut source)
    def _left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        if not _coconut_match_check_1:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #369 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Left, 'Left', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_1 = True  #369 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #369 (line in Coconut source)
                        _coconut_match_check_1 = None  #369 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Left, 'Left', 1, ())  #369 (line in Coconut source)
            if _coconut_match_check_1:  #369 (line in Coconut source)
                x = _coconut_match_set_name_x  #369 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #369 (line in Coconut source)

        if not _coconut_match_check_1:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #370 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Right, 'Right', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_1 = True  #370 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #370 (line in Coconut source)
                        _coconut_match_check_1 = None  #370 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Right, 'Right', 1, ())  #370 (line in Coconut source)
            if _coconut_match_check_1:  #370 (line in Coconut source)

                return nothing  #370 (line in Coconut source)



        if not _coconut_match_check_1:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _left[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #367 (line in Coconut source)




if TYPE_CHECKING:  #373 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _right(x: Either[T.Any, _coconut_typevar_B_6]) -> Maybe[_coconut_typevar_B_6]:  #373 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #373 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #373 (line in Coconut source)
                pass  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(x)  #373 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #375 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #375 (line in Coconut source)
            return Just(_coconut_case_x_3)  #375 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #376 (line in Coconut source)
            return nothing  #376 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('1 x')  #373 (line in Coconut source)
    def _right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_2:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #375 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_2 = True  #375 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #375 (line in Coconut source)
                        _coconut_match_check_2 = None  #375 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, Right, 'Right', 1, ())  #375 (line in Coconut source)
            if _coconut_match_check_2:  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #375 (line in Coconut source)

        if not _coconut_match_check_2:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #376 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_2 = True  #376 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #376 (line in Coconut source)
                        _coconut_match_check_2 = None  #376 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #376 (line in Coconut source)
            if _coconut_match_check_2:  #376 (line in Coconut source)

                return nothing  #376 (line in Coconut source)



        if not _coconut_match_check_2:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _right[B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #373 (line in Coconut source)




_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #379 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def unions(events: _coconut.typing.Iterable[Event[_coconut_typevar_A_23]]) -> Event[T.List[_coconut_typevar_A_23]]:  #379 (line in Coconut source)
    """
    unions :: [Event a] -> Event [a]
    -- with a list of all of what happens at the same time, in the order of the events
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(_coconut_partial(unionWith, (_coconut.operator.add)), never, [event.__fmap__(lambda x: [x,]) for event in events])  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #379 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #387 (line in Coconut source)

def concatenate(funcs: _coconut.typing.Iterable[(_coconut.typing.Callable[[_coconut_typevar_A_24], _coconut_typevar_A_24])]) -> _coconut.typing.Callable[[_coconut_typevar_A_24], _coconut_typevar_A_24]:  #387 (line in Coconut source)
    """
    concatenate :: [a -> a] -> (a -> a)
    -- all of the functions, starting with the last one: for accumB(x, unions([...]).__fmap__(concatenate))
    """  #391 (line in Coconut source)
    return lambda x: foldr(lambda func, y: func(y), x, funcs)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatenate)  #387 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #402 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #407 (line in Coconut source)
if TYPE_CHECKING:  #395 (line in Coconut source)
    class _coconut_data_fields_Tidings(_coconut.typing.Tuple['Behavior[_coconut_typevar_A_25]', 'Event[_coconut_typevar_A_25]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_25]):  #395 (line in Coconut source)
        __match_args__ = ('facts', 'rumors')  #395 (line in Coconut source)
        def __new__(cls, facts: 'Behavior[_coconut_typevar_A_25]', rumors: 'Event[_coconut_typevar_A_25]'):  #395 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def facts(self) -> 'Behavior[_coconut_typevar_A_25]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def rumors(self) -> 'Event[_coconut_typevar_A_25]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    class _coconut_data_fields_Tidings(_coconut.NamedTuple("Tidings", [("facts", 'Behavior[_coconut_typevar_A_25]'), ("rumors", 'Event[_coconut_typevar_A_25]')]), _coconut.typing.Generic[_coconut_typevar_A_25]):  #395 (line in Coconut source)
        __slots__ = ()  #395 (line in Coconut source)
class Tidings(_coconut_data_fields_Tidings[_coconut_typevar_A_25], _coconut.typing.Generic[_coconut_typevar_A_25]):  #395 (line in Coconut source)
    """
    data Tidings a = T {facts :: Behavior a, rumors :: Event a}
    -- a behavior, and an event for when a user wants it to change, which it
    --  doesn't necessarily do then: an Applicative
    """  #400 (line in Coconut source)

    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('facts', 'rumors')  #395 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        facts: Behavior[_coconut_typevar_A_25]  #395 (line in Coconut source)
        rumors: Event[_coconut_typevar_A_25]  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (facts, rumors,) = _coconut.data_field_getters(2)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_25], _coconut_typevar_B_7]) -> Tidings[_coconut_typevar_B_7]:  #402 (line in Coconut source)
        return Tidings(  #402 (line in Coconut source)
            self.facts.__fmap__(func), self.rumors.__fmap__(func))  #403 (line in Coconut source)


    @staticmethod  #406 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_8) -> Tidings[_coconut_typevar_B_8]:  #407 (line in Coconut source)
        return Tidings(Behavior.__pure__(x), never)  #407 (line in Coconut source)


    @_coconut_tco  #409 (line in Coconut source)
    def __ap__(self, other: Tidings[T.Any]) -> Tidings[T.Any]:  #409 (line in Coconut source)
        return _coconut_tail_call_of(_paired(self, other).__fmap__)(lambda pair: T.cast(T.Any, pair[0])(pair[1]))  #410 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('facts', 'rumors'))  #409 (line in Coconut source)

_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #414 (line in Coconut source)

def _paired(one: Tidings[_coconut_typevar_A_26], other: Tidings[_coconut_typevar_B_9]) -> Tidings[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_9])]:  #414 (line in Coconut source)
    return Tidings(  #414 (line in Coconut source)
        Behavior(  #415 (line in Coconut source)
            lambda: (one.facts.value(), other.facts.value()),  #416 (line in Coconut source)
            unionWith(_first, one.facts.changes, other.facts.changes)),  #417 (line in Coconut source)
        unionWith(  #419 (line in Coconut source)
            lambda x, y: (x[0], y[1]),  #420 (line in Coconut source)
            one.rumors.__fmap__(lambda x: (x, other.facts.value())),  #421 (line in Coconut source)
            other.rumors.__fmap__(lambda y: (one.facts.value(), y))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paired)  #414 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #427 (line in Coconut source)

def tidings(behavior: Behavior[_coconut_typevar_A_27], event: Event[_coconut_typevar_A_27]) -> Tidings[_coconut_typevar_A_27]:  #427 (line in Coconut source)
    """
    tidings :: Behavior a -> Event a -> Tidings a
    """  #430 (line in Coconut source)
    return Tidings(behavior, event)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tidings)  #427 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #434 (line in Coconut source)

def facts(t: Tidings[_coconut_typevar_A_28]) -> Behavior[_coconut_typevar_A_28]:  #434 (line in Coconut source)
    """
    facts :: Tidings a -> Behavior a
    """  #437 (line in Coconut source)
    return t.facts  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(facts)  #434 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #441 (line in Coconut source)

def rumors(t: Tidings[_coconut_typevar_A_29]) -> Event[_coconut_typevar_A_29]:  #441 (line in Coconut source)
    """
    rumors :: Tidings a -> Event a
    """  #444 (line in Coconut source)
    return t.rumors  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rumors)  #441 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "Event",  #449 (line in Coconut source)
    "Behavior",  #450 (line in Coconut source)
    "Handler",  #451 (line in Coconut source)
    "newEvent",  #452 (line in Coconut source)
    "newEventsNamed",  #453 (line in Coconut source)
    "register",  #454 (line in Coconut source)
    "onChange",  #455 (line in Coconut source)
    "currentValue",  #456 (line in Coconut source)
    "unsafeMapIO",  #457 (line in Coconut source)
    "never",  #458 (line in Coconut source)
    "laterE",  #459 (line in Coconut source)
    "laterB",  #460 (line in Coconut source)
    "filterJust",  #461 (line in Coconut source)
    "unionWith",  #462 (line in Coconut source)
    "accumE",  #463 (line in Coconut source)
    "apply",  #464 (line in Coconut source)
    "stepper", "_coconut_op_U3c_U40_U3e", "_coconut_op_U3c_U40",  #465 (line in Coconut source)
    "filterE",  #468 (line in Coconut source)
    "filterApply",  #469 (line in Coconut source)
    "whenE",  #470 (line in Coconut source)
    "split",  #471 (line in Coconut source)
    "unions",  #472 (line in Coconut source)
    "concatenate",  #473 (line in Coconut source)
    "accumB",  #474 (line in Coconut source)
    "mapAccum",  #475 (line in Coconut source)
    "Tidings",  #476 (line in Coconut source)
    "tidings",  #477 (line in Coconut source)
    "facts",  #478 (line in Coconut source)
    "rumors"]  #479 (line in Coconut source)
