#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb237a43

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Polysemy/Final.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Final (from the polysemy package): the monad that a program ends up
in, which interpreters can run a program's own actions in. That's what
interpreters into IO such as asyncToIOFinal are made from.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Embed  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Inspector  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Union  #11 (line in Coconut source)
from prelude.Polysemy.Internal import Weaving  #11 (line in Coconut source)
from prelude.Polysemy.Internal import fill  #11 (line in Coconut source)
from prelude.Polysemy.Internal import hoistSem  #11 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #11 (line in Coconut source)
from prelude.Polysemy.Internal import isFor  #11 (line in Coconut source)
from prelude.Polysemy.Internal import keyOf  #11 (line in Coconut source)
from prelude.Polysemy.Internal import past  #11 (line in Coconut source)
from prelude.Polysemy.Internal import run  #11 (line in Coconut source)
from prelude.Polysemy.Internal import running  #11 (line in Coconut source)
from prelude.Polysemy.Internal import send  #11 (line in Coconut source)


#: what withWeavingToFinal takes: a function of the interpreters' state, of a
#: way to run an action that has that state, and of a way to look inside it
if TYPE_CHECKING:  #33 (line in Coconut source)
    ThroughWeavingToFinal = _coconut.TypeAliasType("ThroughWeavingToFinal", '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], Maybe[T.Any]]], T.Any]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    ThroughWeavingToFinal = _coconut_type_alias('ThroughWeavingToFinal', '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], Maybe[T.Any]]], T.Any]', _coconut.globals())  #33 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Final(_coconut.typing.Tuple['ThroughWeavingToFinal'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('withWeaving',)  #36 (line in Coconut source)
        def __new__(cls, withWeaving: 'ThroughWeavingToFinal') -> 'Final[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def withWeaving(self) -> 'ThroughWeavingToFinal':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Final(_coconut.NamedTuple("Final", [("withWeaving", 'ThroughWeavingToFinal')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Final(_coconut_data_fields_Final[_coconut_typevar_A_0], Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    newtype Final m z a where
      WithWeavingToFinal :: ThroughWeavingToFinal m z a -> Final m z a
    """  #40 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('withWeaving',)  #36 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        withWeaving: ThroughWeavingToFinal  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (withWeaving,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('withWeaving',))  #36 (line in Coconut source)

@_coconut_tco  #43 (line in Coconut source)
def withWeavingToFinal(func: ThroughWeavingToFinal) -> Sem[T.Any]:  #43 (line in Coconut source)
    """
    withWeavingToFinal :: forall m r a. Member (Final m) r => ThroughWeavingToFinal m (Sem r) a -> Sem r a
    -- an action of the final monad, whose result has the state in it
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(send)(Final(func))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withWeavingToFinal)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def embedFinal(m: T.Any) -> Sem[T.Any]:  #51 (line in Coconut source)
    """
    embedFinal :: (Member (Final m) r, Functor m) => m a -> Sem r a
    -- an action of the final monad
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(withWeavingToFinal)(lambda state, _distrib, _inspect: fmap(_coconut_partial(fill, state), m))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedFinal)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def runFinal(m: Action[T.Any]) -> T.Any:  #59 (line in Coconut source)
    """
    runFinal :: Monad m => Sem '[Final m] a -> m a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(running)(  #63 (line in Coconut source)
        Final,  #64 (line in Coconut source)
        lambda op, run_inside: fmap(op.weaveResult, op.weaveEffect.withWeaving(  #65 (line in Coconut source)
            op.weaveState, _coconut_base_compose(op.weaveDistrib, (run_inside, 0, False)), op.weaveInspect)),  #66 (line in Coconut source)
        m)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFinal)  #59 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def embedToFinal(m: Action[_coconut_typevar_A_1]) -> Sem[_coconut_typevar_A_1]:  #72 (line in Coconut source)
    """
    embedToFinal :: (Member (Final m) r, Functor m) => Sem (Embed m ': r) a -> Sem r a
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Embed, lambda op: embedFinal(op.unEmbed), m)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedToFinal)  #72 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def finalToFinal(to: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #79 (line in Coconut source)
    """
    finalToFinal :: forall m1 m2 r a. Member (Final m2) r => (forall x. m1 x -> m2 x) -> (forall x. m2 x -> m1 x) -> Sem (Final m1 ': r) a -> Sem r a
    -- changes the final monad, given how to turn actions into the other one's
    --  and back
    """  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _coconut_where_through_0(op: Union) -> Union:  #86 (line in Coconut source)
        if not isFor(Final, op):  #87 (line in Coconut source)
            return _coconut_tail_call_of(past)(Final, op)  #88 (line in Coconut source)
        func = op.weaving.weaveEffect.withWeaving  #89 (line in Coconut source)
        return _coconut_tail_call_of(op._replace)(weaving=op.weaving._replace(weaveEffect=Final(  #90 (line in Coconut source)
            lambda state, distrib, inspect: to(func(state, _coconut_base_compose(distrib, (back, 0, False)), inspect)))))  #91 (line in Coconut source)


    # Interpreters that run an operation's actions in the final monad:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_through_0, None, lambda: {"Union": lambda: Union})  #86 (line in Coconut source)


    return _coconut_tail_call_of(hoistSem)(_coconut_where_through_0, m)  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalToFinal)  #79 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #98 (line in Coconut source)
class Strategy(Effect[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #98 (line in Coconut source)
    """
    data Strategy m f n z a
    -- what an interpretFinal's handler can do with an operation's actions
    """  #102 (line in Coconut source)


class GetInitialState(_coconut.collections.namedtuple("GetInitialState", ()), Strategy[T.Any]):  #105 (line in Coconut source)
    """GetInitialState :: Strategy m f n z (f ())"""  #106 (line in Coconut source)


    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ()  #105 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #105 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #105 (line in Coconut source)
        __iter_getitem__ = None  #105 (line in Coconut source)

_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[T.Any], T.Any]  #109 (line in Coconut source)
class HoistInterpretation(_coconut.NamedTuple("HoistInterpretation", [("func", '_coconut.typing.Callable[[T.Any], Action[T.Any]]')]),  #109 (line in Coconut source)
    Strategy[_coconut.Annotated['_coconut.typing.Callable[[T.Any], T.Any]', _coconut_type_expr_0]]):  #111 (line in Coconut source)
    """HoistInterpretation :: (a -> n b) -> Strategy m f n z (f a -> m (f b))"""  #112 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('func',)  #109 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], Action[T.Any]]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #109 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #109 (line in Coconut source)
        __iter_getitem__ = None  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #109 (line in Coconut source)

class GetInspector(_coconut.collections.namedtuple("GetInspector", ()), Strategy[Inspector]):  #115 (line in Coconut source)
    """GetInspector :: Strategy m f n z (Inspector f)"""  #116 (line in Coconut source)


    #: getInitialStateS :: Sem (WithStrategy m f n) (f ())
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #115 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #115 (line in Coconut source)
        __iter_getitem__ = None  #115 (line in Coconut source)

getInitialStateS: Sem[T.Any] = send(GetInitialState())  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: getInspectorS :: Sem (WithStrategy m f n) (Inspector f)
getInspectorS: Sem[Inspector] = send(GetInspector())  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def bindS(func: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> Sem[_coconut.typing.Callable[[T.Any], T.Any]]:  #126 (line in Coconut source)
    """
    bindS :: (a -> n b) -> Sem (WithStrategy m f n) (f a -> m (f b))
    -- a function from inside an operation, as one to actions of the final monad
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(send)(HoistInterpretation(func))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindS)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def runS(m: Action[T.Any]) -> Sem[T.Any]:  #134 (line in Coconut source)
    """
    runS :: n a -> Sem (WithStrategy m f n) (m (f a))
    -- an action from inside an operation, as one of the final monad
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateS.__bind__)(lambda state: bindS(lambda _: m).__fmap__(lambda func: func(state)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runS)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def liftS(m: T.Any) -> Sem[T.Any]:  #142 (line in Coconut source)
    """
    liftS :: Functor m => m a -> Strategic m n a
    -- an action of the final monad, whose result is the operation's
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateS.__fmap__)(lambda state: fmap(_coconut_partial(fill, state), m))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftS)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def pureS(x: T.Any) -> Sem[T.Any]:  #150 (line in Coconut source)
    """
    pureS :: Applicative m => a -> Strategic m n a
    -- an operation's result
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateS.__fmap__)(lambda state: pure(fill(state, x)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureS)  #150 (line in Coconut source)


def runStrategy(m: Action[T.Any]) -> ThroughWeavingToFinal:  #158 (line in Coconut source)
    """
    runStrategy :: Functor f => Sem '[Strategy m f n] a -> f () -> (forall x. f (n x) -> m (f x)) -> (forall x. f x -> Maybe x) -> a
    """  #161 (line in Coconut source)
    return lambda state, distrib, inspect: run(interpret(  #162 (line in Coconut source)
        Strategy, _coconut_partial(_strategy, state, distrib, inspect), m))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStrategy)  #158 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def _strategy(state: T.Any, distrib: _coconut.typing.Callable[[T.Any], T.Any], inspect: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], op: _coconut.typing.Union[GetInitialState, HoistInterpretation, GetInspector]) -> Sem[T.Any]:  #167 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #167 (line in Coconut source)
            if _coconut.isinstance(op, GetInitialState) or _coconut.isinstance(op, GetInspector) or _coconut.isinstance(op, HoistInterpretation):  #167 (line in Coconut source)
                pass  #167 (line in Coconut source)
            else:  #167 (line in Coconut source)
                _coconut.match_must_be_total(op)  #167 (line in Coconut source)
        if _coconut.isinstance(op, GetInitialState):  #174 (line in Coconut source)
            return Sem.__pure__(state)  #174 (line in Coconut source)
        if _coconut.isinstance(op, GetInspector):  #175 (line in Coconut source)
            return Sem.__pure__(Inspector(inspect))  #175 (line in Coconut source)
        if _coconut.isinstance(op, HoistInterpretation):  #176 (line in Coconut source)
            func = op.func  #176 (line in Coconut source)
            return Sem.__pure__(lambda x: distrib(fmap(func, x)))  #177 (line in Coconut source)


        raise _coconut.NotImplementedError  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('4 state, distrib, inspect, op', {"state": 'T.Any', "distrib": '_coconut.typing.Callable[[T.Any], T.Any]', "inspect": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "op": '_coconut.typing.Union[GetInitialState, HoistInterpretation, GetInspector]', "return": 'Sem[T.Any]'})  #167 (line in Coconut source)
    def _strategy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("state" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, GetInitialState):  #174 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, GetInitialState, 'GetInitialState', 0)  #174 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                state = _coconut_match_set_name_state  #174 (line in Coconut source)

                return _coconut_tail_call_of(Sem.__pure__)(state)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("inspect" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_inspect = _coconut_match_args[2]  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, GetInspector):  #175 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, GetInspector, 'GetInspector', 0)  #175 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                inspect = _coconut_match_set_name_inspect  #175 (line in Coconut source)

                return _coconut_tail_call_of(Sem.__pure__)(Inspector(inspect))  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("distrib" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_distrib = _coconut_match_args[1]  #176 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, HoistInterpretation):  #176 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, HoistInterpretation, 'HoistInterpretation', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                distrib = _coconut_match_set_name_distrib  #176 (line in Coconut source)
                func = _coconut_match_set_name_func  #176 (line in Coconut source)

                return _coconut_tail_call_of(Sem.__pure__)(lambda x: distrib(fmap(func, x)))  #177 (line in Coconut source)



        if _coconut_match_check_0 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strategy', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




@_coconut_tco  #180 (line in Coconut source)
def withStrategicToFinal(m: Action[T.Any]) -> Sem[T.Any]:  #180 (line in Coconut source)
    """
    withStrategicToFinal :: Member (Final m) r => Strategic m (Sem r) a -> Sem r a
    -- an action of the final monad, made with runS and the others
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(withWeavingToFinal)(runStrategy(m))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStrategicToFinal)  #180 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def interpretFinal(  #188 (line in Coconut source)
    effect: T.Any,  #189 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #190 (line in Coconut source)
    m: Action[_coconut_typevar_A_4]  #191 (line in Coconut source)
    ) -> Sem[_coconut_typevar_A_4]:  #192 (line in Coconut source)
    """
    interpretFinal :: forall m e r a. Member (Final m) r => (forall x rInitial. e (Sem rInitial) x -> Strategic m (Sem rInitial) x) -> Sem (e ': r) a -> Sem r a
    -- interprets an effect in the final monad: the handler results in an
    --  action of it, such as
    --      runS(m) |> fmap$(action => timeout(1000000, action))
    """  #198 (line in Coconut source)
    _coconut_where_key_0 = keyOf(effect)  #200 (line in Coconut source)

    @_coconut_tco  #202 (line in Coconut source)
    def _coconut_where_through_1(op: Union) -> Union:  #202 (line in Coconut source)
        if not isFor(_coconut_where_key_0, op):  #203 (line in Coconut source)
            return _coconut_tail_call_of(past)(_coconut_where_key_0, op)  #204 (line in Coconut source)
        weaving: Weaving = op.weaving  #205 (line in Coconut source)
        return _coconut_tail_call_of(Union)(Final, 0, weaving._replace(  #206 (line in Coconut source)
            weaveEffect=Final(runStrategy(handler(weaving.weaveEffect)))))  #207 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_through_1, None, lambda: {"Union": lambda: Union})  #202 (line in Coconut source)


    return _coconut_tail_call_of(hoistSem)(_coconut_where_through_1, m)  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretFinal)  #188 (line in Coconut source)


__all__ = [  #211 (line in Coconut source)
    "ThroughWeavingToFinal",  #212 (line in Coconut source)
    "Final",  #213 (line in Coconut source)
    "withWeavingToFinal",  #214 (line in Coconut source)
    "embedFinal",  #215 (line in Coconut source)
    "runFinal",  #216 (line in Coconut source)
    "embedToFinal",  #217 (line in Coconut source)
    "finalToFinal",  #218 (line in Coconut source)
    "Strategy",  #219 (line in Coconut source)
    "GetInitialState",  #220 (line in Coconut source)
    "HoistInterpretation",  #221 (line in Coconut source)
    "GetInspector",  #222 (line in Coconut source)
    "getInitialStateS",  #223 (line in Coconut source)
    "getInspectorS",  #224 (line in Coconut source)
    "bindS",  #225 (line in Coconut source)
    "runS",  #226 (line in Coconut source)
    "liftS",  #227 (line in Coconut source)
    "pureS",  #228 (line in Coconut source)
    "runStrategy",  #229 (line in Coconut source)
    "withStrategicToFinal",  #230 (line in Coconut source)
    "interpretFinal"]  #231 (line in Coconut source)
