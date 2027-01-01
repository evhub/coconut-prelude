#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45d99e3c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Polysemy/Writer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Writer (from the polysemy package): an effect for collecting values
of a monoid.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #12 (line in Coconut source)
from prelude.Control.Exception import mask  #22 (line in Coconut source)
from prelude.Control.Exception import onException  #22 (line in Coconut source)
from prelude.Control.Monad import unless  #23 (line in Coconut source)
from prelude.Data.Monoid import Endo  #24 (line in Coconut source)
from prelude.Polysemy.Final import embedFinal  #25 (line in Coconut source)
from prelude.Polysemy.Final import withWeavingToFinal  #25 (line in Coconut source)
from prelude.Polysemy.Internal import Action  #26 (line in Coconut source)
from prelude.Polysemy.Internal import Effect  #26 (line in Coconut source)
from prelude.Polysemy.Internal import Sem  #26 (line in Coconut source)
from prelude.Polysemy.Internal import Weaving  #26 (line in Coconut source)
from prelude.Polysemy.Internal import fill  #26 (line in Coconut source)
from prelude.Polysemy.Internal import getInspectorT  #26 (line in Coconut source)
from prelude.Polysemy.Internal import interpret  #26 (line in Coconut source)
from prelude.Polysemy.Internal import interpretH  #26 (line in Coconut source)
from prelude.Polysemy.Internal import liftT  #26 (line in Coconut source)
from prelude.Polysemy.Internal import raiseUnder  #26 (line in Coconut source)
from prelude.Polysemy.Internal import runT  #26 (line in Coconut source)
from prelude.Polysemy.Internal import send  #26 (line in Coconut source)
from prelude.Polysemy.Internal import statefulWeaving  #26 (line in Coconut source)
from prelude.Polysemy.Output import Output  #41 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #44 (line in Coconut source)
class Writer(Effect[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
    """
    data Writer o m a where
        Tell   :: o -> Writer o m ()
        Listen :: forall o m a. m a -> Writer o m (o, a)
        Pass   :: m (o -> o, a) -> Writer o m a
    """  #50 (line in Coconut source)


class Tell(_coconut.NamedTuple("Tell", [("value", 'T.Any')]), Writer[Unit]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('value',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        value: T.Any  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #53 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #53 (line in Coconut source)
        __iter_getitem__ = None  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #53 (line in Coconut source)
_coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[T.Any, T.Any])  #54 (line in Coconut source)
class Listen(_coconut.NamedTuple("Listen", [("action", 'Action[T.Any]')]), Writer[_coconut.Annotated['(_coconut.tuple[T.Any, T.Any])', _coconut_type_expr_0]]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('action',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        action: Action[T.Any]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #54 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #54 (line in Coconut source)
        __iter_getitem__ = None  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #54 (line in Coconut source)
class Pass(_coconut.NamedTuple("Pass", [("action", 'Action[T.Any]')]), Writer[T.Any]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('action',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        action: Action[T.Any]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def tell(value: T.Any) -> Sem[Unit]:  #58 (line in Coconut source)
    """
    tell :: Member (Writer o) r => o -> Sem r ()
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(send)(Tell(value))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tell)  #58 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def listen(m: Action[_coconut_typevar_A_1]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_1])]:  #65 (line in Coconut source)
    """
    listen :: forall o r a. Member (Writer o) r => Sem r a -> Sem r (o, a)
    -- also results in what m tells
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(send)(Listen(m))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def pass_(m: Action[(_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], T.Any], T.Any])]) -> Sem[T.Any]:  #73 (line in Coconut source)
    """
    pass :: forall o r a. Member (Writer o) r => Sem r (o -> o, a) -> Sem r a
    -- changes what m tells with the function that it results in
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(send)(Pass(m))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_)  #73 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def censor(func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[_coconut_typevar_A_2]) -> Sem[_coconut_typevar_A_2]:  #81 (line in Coconut source)
    """
    censor :: Member (Writer o) r => (o -> o) -> Sem r a -> Sem r a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(pass_)(m.__fmap__(lambda x: (func, x)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censor)  #81 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def outputToWriter(m: Action[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #88 (line in Coconut source)
    """
    outputToWriter :: Member (Writer o) r => Sem (Output o ': r) a -> Sem r a
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(Output, lambda op: tell(op.value), m)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputToWriter)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _changed_by(inspect: T.Any, result: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #95 (line in Coconut source)
    """The function that the action of a pass_ results in, if it has a result."""  #96 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(ident, _coconut.operator.itemgetter((0)), inspect(result))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_by)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def runWriter(m: Action[_coconut_typevar_A_4]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_4])]:  #100 (line in Coconut source)
    """
    runWriter :: Monoid o => Sem (Writer o ': r) a -> Sem r (o, a)
    """  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _coconut_where_handler_0(weaving: Weaving, before: T.Any) -> Sem[(_coconut.typing.Tuple[T.Any, T.Any])]:  #105 (line in Coconut source)
        operation: _coconut.typing.Union[Tell, Listen, Pass] = weaving.weaveEffect  #106 (line in Coconut source)

        @_coconut_tco  #108 (line in Coconut source)
        def inside(action: Action[T.Any]) -> Sem[(_coconut.typing.Tuple[T.Any, T.Any])]:  #108 (line in Coconut source)
            return _coconut_tail_call_of(runWriter)(weaving.weaveDistrib(fill(weaving.weaveState, action)))  #109 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside, None, lambda: {"Action": lambda: Action, "T": lambda: T, "Sem": lambda: Sem, "_coconut": lambda: _coconut})  #108 (line in Coconut source)


        _coconut_case_match_to_0 = operation  #111 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #112 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #112 (line in Coconut source)
            value = _coconut.unmatched  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Tell):  #112 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Tell, 'Tell', 1)  #112 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_0[0]  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0:  #112 (line in Coconut source)
            value = _coconut_match_set_name_value  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return _coconut_tail_call_of(Sem.__pure__)((mappend(before, value), weaving.finish(())))  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #114 (line in Coconut source)
                action = _coconut.unmatched  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Listen):  #114 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Listen, 'Listen', 1)  #114 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_1[0]  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                action = _coconut_match_set_name_action  #114 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_lambda_0 = (  #116 (line in Coconut source)
                        lambda _coconut_lambda_arg_0: ([((  #115 (line in Coconut source)
                        mappend(before, told),  #116 (line in Coconut source)
                        weaving.weaveResult(fmap(lambda x: (told, x), xs)))) for  #117 (line in Coconut source)
                        [told, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #115 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
                        if TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_match_set_name_told = _coconut.unmatched  #115 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut.unmatched  #115 (line in Coconut source)
                            told = _coconut.unmatched  #115 (line in Coconut source)
                            xs = _coconut.unmatched  #115 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #115 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #115 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #115 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                        _coconut_match_set_name_told = _coconut_match_temp_2[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_2[1]  #115 (line in Coconut source)
                        if _coconut_match_kwargs:  #115 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
                        told = _coconut_match_set_name_told  #115 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #115 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #115 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((told, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)
                        return (mappend(before, told),  #116 (line in Coconut source)
                            weaving.weaveResult(fmap(lambda x: (told, x), xs)))  #117 (line in Coconut source)

                return _coconut_tail_call_of(inside(action).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #115 (line in Coconut source)
                    mappend(before, told),  #116 (line in Coconut source)
                    weaving.weaveResult(fmap(lambda x: (told, x), xs)))) for  #117 (line in Coconut source)
                    [told, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #115 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #119 (line in Coconut source)
                action = _coconut.unmatched  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pass):  #119 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Pass, 'Pass', 1)  #119 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #119 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_3[0]  #119 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0:  #119 (line in Coconut source)
                action = _coconut_match_set_name_action  #119 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_lambda_1 = (  #121 (line in Coconut source)
                        lambda _coconut_lambda_arg_0: ([((  #120 (line in Coconut source)
                        mappend(before, _changed_by(weaving.weaveInspect, xs)(told)),  #121 (line in Coconut source)
                        weaving.weaveResult(fmap(_coconut.operator.itemgetter((1)), xs)))) for  #122 (line in Coconut source)
                        [told, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #120 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
                        if TYPE_CHECKING:  #120 (line in Coconut source)
                            _coconut_match_set_name_told = _coconut.unmatched  #120 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut.unmatched  #120 (line in Coconut source)
                            told = _coconut.unmatched  #120 (line in Coconut source)
                            xs = _coconut.unmatched  #120 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #120 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #120 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #120 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
                        _coconut_match_set_name_told = _coconut_match_temp_4[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_4[1]  #120 (line in Coconut source)
                        if _coconut_match_kwargs:  #120 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((told, xs))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
                        told = _coconut_match_set_name_told  #120 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #120 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #120 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((told, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
                        return (mappend(before, _changed_by(weaving.weaveInspect, xs)(told)),  #121 (line in Coconut source)
                            weaving.weaveResult(fmap(_coconut.operator.itemgetter((1)), xs)))  #122 (line in Coconut source)

                return _coconut_tail_call_of(inside(action).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #120 (line in Coconut source)
                    mappend(before, _changed_by(weaving.weaveInspect, xs)(told)),  #121 (line in Coconut source)
                    weaving.weaveResult(fmap(_coconut.operator.itemgetter((1)), xs)))) for  #122 (line in Coconut source)
                    [told, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #120 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Tell) or _coconut.isinstance(_coconut_case_match_to_0, Listen) or _coconut.isinstance(_coconut_case_match_to_0, Pass):  #111 (line in Coconut source)
                    _coconut.match_already_handled()  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #111 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #111 (line in Coconut source)
                assert not _coconut.isinstance(operation, (Tell, Listen, Pass))  #111 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_handler_0, None, lambda: {"Weaving": lambda: Weaving, "T": lambda: T, "Sem": lambda: Sem, "_coconut": lambda: _coconut})  #105 (line in Coconut source)


    return _coconut_tail_call_of(statefulWeaving)(Writer, _coconut_where_handler_0, mempty, m)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriter)  #100 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def runWriterAssocR(m: Action[_coconut_typevar_A_5]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_5])]:  #126 (line in Coconut source)
    """
    runWriterAssocR :: Monoid o => Sem (Writer o ': r) a -> Sem r (o, a)
    -- like runWriter, but puts what's told together from the right, which is
    --  faster for some monoids
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_from_endo)(runWriter(writerToEndoWriter(raiseUnder(Writer, Writer, m))))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterAssocR)  #126 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _from_endo(m: Sem[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Sem[(_coconut.typing.Tuple[T.Any, T.Any])]:  #135 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((_applied(told), x)) for [told, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #136 (line in Coconut source)
    else:  #136 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #136 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_set_name_told = _coconut.unmatched  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #136 (line in Coconut source)
                told = _coconut.unmatched  #136 (line in Coconut source)
                x = _coconut.unmatched  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((told, x))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #136 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((told, x))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            _coconut_match_set_name_told = _coconut_match_temp_5[0]  #136 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[1]  #136 (line in Coconut source)
            if _coconut_match_kwargs:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((told, x))', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            told = _coconut_match_set_name_told  #136 (line in Coconut source)
            x = _coconut_match_set_name_x  #136 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #136 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((told, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
            return (_applied(told), x)  #136 (line in Coconut source)

    return _coconut_tail_call_of(m.__fmap__)(((lambda _coconut_lambda_arg_0: ([((_applied(told), x)) for [told, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_endo)  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _applied(told: T.Any) -> T.Any:  #139 (line in Coconut source)
    if (isinstance)(told, Endo):  #140 (line in Coconut source)
        return _coconut_tail_call_of(told.appEndo)(mempty)  #140 (line in Coconut source)
    return told  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #139 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def writerToEndoWriter(m: Action[_coconut_typevar_A_6]) -> Sem[_coconut_typevar_A_6]:  #144 (line in Coconut source)
    """
    writerToEndoWriter :: (Monoid o, Member (Writer (Endo o)) r) => Sem (Writer o ': r) a -> Sem r a
    """  #147 (line in Coconut source)

    @do  #149 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "Tell": lambda: not TYPE_CHECKING and Tell, "Listen": lambda: not TYPE_CHECKING and Listen, "Pass": lambda: not TYPE_CHECKING and Pass, "Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #150 (line in Coconut source)
    async def handle(op: _coconut.typing.Union[Tell, Listen, Pass]) -> Sem[T.Any]:  #150 (line in Coconut source)
        _coconut_case_match_to_1 = op  #151 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #152 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #152 (line in Coconut source)
            value = _coconut.unmatched  #152 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Tell):  #152 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_1, Tell, 'Tell', 1)  #152 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #152 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_6[0]  #152 (line in Coconut source)
                _coconut_case_match_check_1 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_1:  #152 (line in Coconut source)
            value = _coconut_match_set_name_value  #152 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #152 (line in Coconut source)
            return liftT(tell(Endo(_coconut_partial(mappend, value))))  #153 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #154 (line in Coconut source)
                action = _coconut.unmatched  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Listen):  #154 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_1, Listen, 'Listen', 1)  #154 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_7[0]  #154 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_1:  #154 (line in Coconut source)
                action = _coconut_match_set_name_action  #154 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
                told, result = await listen(writerToEndoWriter(await runT(action)))  #155 (line in Coconut source)
                return Sem.__pure__(fmap(lambda x: (_applied(told), x), result))  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #157 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #157 (line in Coconut source)
                action = _coconut.unmatched  #157 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Pass):  #157 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_1, Pass, 'Pass', 1)  #157 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #157 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_8[0]  #157 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_case_match_check_1:  #157 (line in Coconut source)
                action = _coconut_match_set_name_action  #157 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
                inspector = await getInspectorT  #158 (line in Coconut source)
                inner = await runT(action)  #159 (line in Coconut source)
                return pass_(writerToEndoWriter(inner).__fmap__(lambda result:  #160 (line in Coconut source)
                    (lambda told: Endo(_coconut_partial(mappend,  #161 (line in Coconut source)
                        _changed_by(inspector.inspect, result)(_applied(told)))),  #162 (line in Coconut source)
                    fmap(_coconut.operator.itemgetter((1)), result))))  #164 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Tell) or _coconut.isinstance(_coconut_case_match_to_1, Listen) or _coconut.isinstance(_coconut_case_match_to_1, Pass):  #151 (line in Coconut source)
                    _coconut.match_already_handled()  #151 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #151 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #151 (line in Coconut source)
                assert not _coconut.isinstance(op, (Tell, Listen, Pass))  #151 (line in Coconut source)


    return _coconut_tail_call_of(interpretH)(Writer, handle, m)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToEndoWriter)  #144 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def runWriterTVar(tvar: TVar[T.Any], m: Action[_coconut_typevar_A_7]) -> Sem[_coconut_typevar_A_7]:  #170 (line in Coconut source)
    """
    runWriterTVar :: (Monoid o, Member (Final IO) r) => TVar o -> Sem (Writer o ': r) a -> Sem r a
    -- tells a TVar, from any thread, and whatever errors there are
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_run_with)(_tell_to(tvar), m)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterTVar)  #170 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def writerToIOFinal(m: Action[_coconut_typevar_A_8]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_8])]:  #178 (line in Coconut source)
    """
    writerToIOFinal :: (Monoid o, Member (Final IO) r) => Sem (Writer o ': r) a -> Sem r (o, a)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(embedFinal(newTVarIO(mempty)).__bind__)(lambda tvar: runWriterTVar(tvar, m).__bind__(  #182 (line in Coconut source)
        lambda x: embedFinal(readTVarIO(tvar)).__fmap__(lambda end: (end, x))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToIOFinal)  #178 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def writerToIOAssocRFinal(m: Action[_coconut_typevar_A_9]) -> Sem[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_9])]:  #187 (line in Coconut source)
    """
    writerToIOAssocRFinal :: (Monoid o, Member (Final IO) r) => Sem (Writer o ': r) a -> Sem r (o, a)
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_from_endo)(writerToIOFinal(writerToEndoWriter(raiseUnder(Writer, Writer, m))))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerToIOAssocRFinal)  #187 (line in Coconut source)


def _tell_to(tvar: TVar[T.Any]) -> _coconut.typing.Callable[[T.Any], STM[Unit]]:  #194 (line in Coconut source)
    return lambda value: modifyTVar(tvar, _coconut_complex_partial(mappend, {1: value}, 2, ()))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tell_to)  #194 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def _run_with(write: _coconut.typing.Callable[[T.Any], STM[Unit]], m: Action[_coconut_typevar_A_10]) -> Sem[_coconut_typevar_A_10]:  #198 (line in Coconut source)
    """
    Tells with an STM action. What's told inside of a listen or a pass_ goes to
    a TVar of its own until that's over. Other threads that were started there
    can go on telling after that, so a switch says when it is.
    """  #203 (line in Coconut source)

    @_coconut_tco  #205 (line in Coconut source)
    def inside(  #205 (line in Coconut source)
        action: T.Any,  #206 (line in Coconut source)
        write_inside: _coconut.typing.Callable[[TVar[T.Any], TVar[bool]], (_coconut.typing.Callable[[T.Any], STM[Unit]])],  #207 (line in Coconut source)
        commit: _coconut.typing.Callable[[TVar[T.Any], TVar[bool], _coconut.typing.Callable[[T.Any], T.Any]], IO[T.Any]],  #208 (line in Coconut source)
        result_of: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #209 (line in Coconut source)
        inspect: T.Any  #210 (line in Coconut source)
        ) -> Sem[T.Any]:  #211 (line in Coconut source)
        @_coconut_tco  #212 (line in Coconut source)
        def in_final(  #212 (line in Coconut source)
            state: T.Any,  #213 (line in Coconut source)
            distrib: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #214 (line in Coconut source)
            inspect_state: T.Any  #215 (line in Coconut source)
            ) -> IO[T.Any]:  #216 (line in Coconut source)
            @do  #217 (line in Coconut source)
            @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #218 (line in Coconut source)
            async def masked(restore: T.Any) -> IO[T.Any]:  #218 (line in Coconut source)
                tvar = await newTVarIO(mempty)  #219 (line in Coconut source)
                switch = await newTVarIO(False)  #220 (line in Coconut source)
                result = await onException(  #221 (line in Coconut source)
                    restore(  #222 (line in Coconut source)
                        distrib(  #223 (line in Coconut source)
                            fill(state, _run_with(write_inside(tvar, switch), action)))),  #224 (line in Coconut source)
                    commit(tvar, switch, ident))  #227 (line in Coconut source)
                told = await commit(tvar, switch, _changed_by(  #229 (line in Coconut source)
                    lambda xs: inspect_state(xs).__bind__(inspect), result))  #230 (line in Coconut source)
                return IO.__pure__(fmap(_coconut_lambda_partial(fmap, lambda x: result_of(told, x)), result))  #232 (line in Coconut source)


            return _coconut_tail_call_of(mask)(masked)  #234 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_final, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "IO": lambda: IO})  #212 (line in Coconut source)


        return _coconut_tail_call_of(withWeavingToFinal)(in_final)  #236 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inside, None, lambda: {"T": lambda: T,  #205 (line in Coconut source)
        "_coconut": lambda: _coconut, "TVar": lambda: TVar, "bool": lambda: bool, "STM": lambda: STM, "Unit": lambda: Unit,  #207 (line in Coconut source)
        "IO": lambda: IO,  #208 (line in Coconut source)
        "Sem": lambda: Sem})  #211 (line in Coconut source)


    @do  #238 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"_coconut": lambda: not TYPE_CHECKING and _coconut, "Tell": lambda: not TYPE_CHECKING and Tell, "Listen": lambda: not TYPE_CHECKING and Listen, "Pass": lambda: not TYPE_CHECKING and Pass, "Sem": lambda: not TYPE_CHECKING and Sem, "T": lambda: not TYPE_CHECKING and T})  #239 (line in Coconut source)
    async def handle(op: _coconut.typing.Union[Tell, Listen, Pass]) -> Sem[T.Any]:  #239 (line in Coconut source)
        inspector = await getInspectorT  #240 (line in Coconut source)
        _coconut_case_match_to_2 = op  #241 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #242 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #242 (line in Coconut source)
            value = _coconut.unmatched  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Tell):  #242 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_2, Tell, 'Tell', 1)  #242 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_9[0]  #242 (line in Coconut source)
                _coconut_case_match_check_2 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_2:  #242 (line in Coconut source)
            value = _coconut_match_set_name_value  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
            return liftT(embedFinal(atomically(write(value))))  #243 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #244 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #244 (line in Coconut source)
                action = _coconut.unmatched  #244 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Listen):  #244 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_2, Listen, 'Listen', 1)  #244 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #244 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_10[0]  #244 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_case_match_check_2:  #244 (line in Coconut source)
                action = _coconut_match_set_name_action  #244 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #244 (line in Coconut source)
                return inside(  #245 (line in Coconut source)
                    await runT(action),  #246 (line in Coconut source)
                    lambda tvar, switch: (lambda value: (  #247 (line in Coconut source)
                        readTVar(switch)  #248 (line in Coconut source)
                        .__bind__(lambda over: unless(over, _tell_to(tvar)(value)))  #249 (line in Coconut source)
                        .__bind__(lambda _: write(value)))),  #250 (line in Coconut source)
                    lambda tvar, switch, _: atomically(  #252 (line in Coconut source)
                        writeTVar(switch, True).__bind__(lambda _: readTVar(tvar))),  #253 (line in Coconut source)
                    lambda told, x: (told, x),  #255 (line in Coconut source)
                    const(nothing))  #256 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                _coconut_match_set_name_action = _coconut.unmatched  #258 (line in Coconut source)
                action = _coconut.unmatched  #258 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Pass):  #258 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_2, Pass, 'Pass', 1)  #258 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #258 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_11[0]  #258 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_case_match_check_2:  #258 (line in Coconut source)
                action = _coconut_match_set_name_action  #258 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
                return inside(  #259 (line in Coconut source)
                    await runT(action),  #260 (line in Coconut source)
                    lambda tvar, switch: (lambda value: readTVar(switch).__bind__(  #261 (line in Coconut source)
                        lambda over: (write if over else _tell_to(tvar))(value))),  #262 (line in Coconut source)
                    lambda tvar, switch, func: atomically(readTVar(switch).__bind__(lambda over: (  #264 (line in Coconut source)
                        unless(over, readTVar(tvar).__bind__(_coconut_base_compose(func, (write, 0, False))))  #265 (line in Coconut source)
                        .__bind__(lambda _: writeTVar(switch, True))))),  #266 (line in Coconut source)
                    lambda _, x: x[1],  #268 (line in Coconut source)
                    inspector.inspect)  #269 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #241 (line in Coconut source)
            if TYPE_CHECKING:  #241 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Tell) or _coconut.isinstance(_coconut_case_match_to_2, Listen) or _coconut.isinstance(_coconut_case_match_to_2, Pass):  #241 (line in Coconut source)
                    _coconut.match_already_handled()  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #241 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #241 (line in Coconut source)
                assert not _coconut.isinstance(op, (Tell, Listen, Pass))  #241 (line in Coconut source)


    return _coconut_tail_call_of(interpretH)(Writer, handle, m)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #198 (line in Coconut source)


__all__ = [  #275 (line in Coconut source)
    "Writer",  #276 (line in Coconut source)
    "Tell",  #277 (line in Coconut source)
    "Listen",  #278 (line in Coconut source)
    "Pass",  #279 (line in Coconut source)
    "tell",  #280 (line in Coconut source)
    "listen",  #281 (line in Coconut source)
    "pass_",  #282 (line in Coconut source)
    "censor",  #283 (line in Coconut source)
    "outputToWriter",  #284 (line in Coconut source)
    "runWriter",  #285 (line in Coconut source)
    "runWriterAssocR",  #286 (line in Coconut source)
    "writerToEndoWriter",  #287 (line in Coconut source)
    "runWriterTVar",  #288 (line in Coconut source)
    "writerToIOFinal",  #289 (line in Coconut source)
    "writerToIOAssocRFinal"]  #290 (line in Coconut source)
