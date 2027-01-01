#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21053524

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_unification.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Unification (the unification-fd package)."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.classes import alt  #7 (line in Coconut source)
from prelude.base.classes import empty  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Foldable  #8 (line in Coconut source)
from prelude.base.deriving import Functor  #8 (line in Coconut source)
from prelude.base.deriving import Traversable  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.foldable import toList  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #13 (line in Coconut source)
from prelude.Control.Monad.Logic import observeAll  #14 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #15 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Control.Unification")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Control.Unification import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Control.Unification import _coconut_op_U3d_U3d_U3d  #18 (line in Coconut source)
from prelude.Control.Unification import _coconut_op_U3d_U7e_U3d  #18 (line in Coconut source)
from prelude.Control.Unification.IntVar import evalIntBindingT  #19 (line in Coconut source)
from prelude.Control.Unification.IntVar import execIntBindingT  #19 (line in Coconut source)
from prelude.Control.Unification.IntVar import IntBindingT  #19 (line in Coconut source)
from prelude.Control.Unification.IntVar import IntVar  #19 (line in Coconut source)
from prelude.Control.Unification.IntVar import runIntBindingT  #19 (line in Coconut source)
from prelude.Control.Unification.STVar import runSTBinding  #22 (line in Coconut source)
from prelude.Control.Unification.STVar import STBinding  #22 (line in Coconut source)
from prelude.Data.Fix import Fix  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #24 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #27 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Type'))  #28 (line in Coconut source)
class _coconut_union_Type(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Type[_coconut.typing.Any]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Type[_coconut.typing.Any]]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Con', 'Fun')  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Con(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('name', 'args')  #29 (line in Coconut source)
        def __new__(cls, name: 'str', args: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def name(self) -> 'str':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def args(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Con(_coconut.NamedTuple("Con", [("name", 'str'), ("args", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Con(_coconut_union_Type[_coconut_typevar_A_0], _coconut_data_fields_Con[_coconut_typevar_A_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'args')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        args: _coconut.typing.Sequence[_coconut_typevar_A_0]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args'))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Fun(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('arg', 'res')  #30 (line in Coconut source)
        def __new__(cls, arg: '_coconut_typevar_A_0', res: '_coconut_typevar_A_0'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def arg(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def res(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Fun(_coconut.NamedTuple("Fun", [("arg", '_coconut_typevar_A_0'), ("res", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Fun(_coconut_union_Type[_coconut_typevar_A_0], _coconut_data_fields_Fun[_coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('arg', 'res')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        arg: _coconut_typevar_A_0  #30 (line in Coconut source)
        res: _coconut_typevar_A_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg, res,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg', 'res'))  #30 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Type: _coconut.typing.TypeAlias = _coconut.typing.Union[Con[_coconut_typevar_A_0], Fun[_coconut_typevar_A_0]]  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Type.__union_variants__ = (Con, Fun)  #28 (line in Coconut source)
    _coconut_union_Type.__union__ = _coconut_union_Type  #28 (line in Coconut source)
    Type = _coconut_union_Type  #28 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def _con(name: str, *args: T.Any) -> T.Any:  #33 (line in Coconut source)
    return _coconut_tail_call_of(UTerm)(Con(name, list(args)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_con)  #33 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def _fun(arg: T.Any, res: T.Any) -> T.Any:  #36 (line in Coconut source)
    return _coconut_tail_call_of(UTerm)(Fun(arg, res))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fun)  #36 (line in Coconut source)


_int = _con("Int")  #39 (line in Coconut source)
_bool = _con("Bool")  #40 (line in Coconut source)

#: -- how to run an action in each of the monads
_RUNNERS = {  #43 (line in Coconut source)
    "IntVar": _coconut_base_compose(runExceptT, (evalIntBindingT, 0, False), (runIdentity, 0, False)),  #44 (line in Coconut source)
    "STVar": _coconut_base_compose(runExceptT, (runSTBinding, 0, False))}  #45 (line in Coconut source)

each_monad = pytest.mark.parametrize("run", _RUNNERS.values(), ids=_RUNNERS)  #48 (line in Coconut source)


@each_monad  #51 (line in Coconut source)
@_coconut_lazy_annotated  #52 (line in Coconut source)
def test_unify(run: T.Any) -> None:  #52 (line in Coconut source)
    @do  #53 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #54 (line in Coconut source)
    async def example() -> T.Any:  #54 (line in Coconut source)
        a, b, c = await freeVar, await freeVar, await freeVar  #55 (line in Coconut source)
        left = _fun(UVar(a), _con("List", UVar(b)))  #56 (line in Coconut source)
        right = _fun(_con("List", UVar(c)), UVar(a))  #57 (line in Coconut source)
        await unify(left, right)  #58 (line in Coconut source)
        await unify(UVar(c), _int)  #59 (line in Coconut source)
        same = await equals(left, right)  #60 (line in Coconut source)
        return fmap(lambda t: (same, t), applyBindings(left))  #61 (line in Coconut source)


    list_int = _con("List", _int)  #63 (line in Coconut source)
    # (the variables are different, but they stand for the same)
    assert run(example()) == Right((False, _fun(list_int, list_int)))  #65 (line in Coconut source)



@each_monad  #68 (line in Coconut source)
@_coconut_lazy_annotated  #69 (line in Coconut source)
def test_mismatches(run: T.Any) -> None:  #69 (line in Coconut source)
    assert run(unify(_int, _bool)) == Left(  #70 (line in Coconut source)
        MismatchFailure(Con("Int", []), Con("Bool", [])))  #71 (line in Coconut source)
    assert (isinstance)(run(unify(_con("P", _int), _con("P"))), Left)  #73 (line in Coconut source)
    assert (isinstance)(run(unify(_int, _fun(_int, _int))), Left)  #74 (line in Coconut source)
    assert run(unify(_fun(_int, _bool), _fun(_int, _int))) == Left(  #75 (line in Coconut source)
        MismatchFailure(Con("Bool", []), Con("Int", [])))  #76 (line in Coconut source)
    assert run(unify(_fun(_int, _bool), _fun(_int, _bool))) == Right(_fun(_int, _bool))  #78 (line in Coconut source)



@each_monad  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
def test_occurs_check(run: T.Any) -> None:  #82 (line in Coconut source)
    @do  #83 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #84 (line in Coconut source)
    async def inside_itself(unifier: T.Any) -> T.Any:  #84 (line in Coconut source)
        a = await freeVar  #85 (line in Coconut source)
        await unifier(UVar(a), _fun(UVar(a), _int))  #86 (line in Coconut source)
        return pure(a)  #87 (line in Coconut source)


    @do  #89 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #90 (line in Coconut source)
    async def applied() -> T.Any:  #90 (line in Coconut source)
        a = await inside_itself(unify)  #91 (line in Coconut source)
        return applyBindings(UVar(a))  #92 (line in Coconut source)


    @do  #94 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #95 (line in Coconut source)
    async def again() -> T.Any:  #95 (line in Coconut source)
        a = await inside_itself(unify)  #96 (line in Coconut source)
        b = await inside_itself(unify)  #97 (line in Coconut source)
        return unify(UVar(a), UVar(b))  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def fails_on_itself(m: T.Any) -> bool:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            return run(m).__toList__() == [] and (  #100 (line in Coconut source)
                (isinstance)(T.cast(T.Any, run(m)).x, OccursFailure))  #101 (line in Coconut source)
        else:  #100 (line in Coconut source)
            _coconut_tail_operand_0 = run(m).__toList__() == []  #100 (line in Coconut source)
            if not _coconut_tail_operand_0:  #101 (line in Coconut source)
                return _coconut_tail_operand_0  #101 (line in Coconut source)
            return _coconut_tail_call_of((isinstance))(T.cast(T.Any, run(m)).x, OccursFailure)  #101 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails_on_itself, None, lambda: {"T": lambda: T, "bool": lambda: bool})  #100 (line in Coconut source)


    assert (isinstance)(run(inside_itself(unify)), Right)  #104 (line in Coconut source)
    assert all(map(fails_on_itself, [inside_itself(unifyOccurs), applied(), again()]))  #105 (line in Coconut source)
    assert run(applyBindings(_int)) == Right(_int) == run(unifyOccurs(_int, _int))  #106 (line in Coconut source)



@each_monad  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
def test_comparing(run: T.Any) -> None:  #110 (line in Coconut source)
    @do  #111 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #112 (line in Coconut source)
    async def example() -> T.Any:  #112 (line in Coconut source)
        a, b, c = await freeVar, await freeVar, await freeVar  #113 (line in Coconut source)
        d = await newVar(_int)  #114 (line in Coconut source)
        left, right = _fun(UVar(a), UVar(b)), _fun(UVar(b), UVar(c))  #115 (line in Coconut source)
        same = [  #116 (line in Coconut source)
            await ((_coconut_op_U3d_U3d_U3d)(left, left)), await ((_coconut_op_U3d_U3d_U3d)(left, right)), await ((_coconut_op_U3d_U3d_U3d)(UVar(d), _int)),  #117 (line in Coconut source)
            await equals(_con("P", UVar(d)), _con("P", UVar(await newVar(_int))))]  #118 (line in Coconut source)
        ids = [getVarID(v) for v in (a, b, c)]  #120 (line in Coconut source)
        renamed = await ((_coconut_op_U3d_U7e_U3d)(left, right))  #121 (line in Coconut source)
        failures = [  #122 (line in Coconut source)
            await equiv(_fun(UVar(a), UVar(a)), left), await equiv(left, _int),  #123 (line in Coconut source)
            await equiv(UVar(a), _int)]  #124 (line in Coconut source)
        return pure((  #126 (line in Coconut source)
            same, renamed == Just({ids[0]: ids[1], ids[1]: ids[2]}), failures,  #127 (line in Coconut source)
            await equiv(_fun(UVar(d), _int), _fun(_int, _int))))  #128 (line in Coconut source)


    assert run(example()) == Right(  #131 (line in Coconut source)
        ([True, False, False, True], True, [nothing,] * 3, Just(frozendict())))  #132 (line in Coconut source)



@each_monad  #136 (line in Coconut source)
@_coconut_lazy_annotated  #137 (line in Coconut source)
def test_subsumes(run: T.Any) -> None:  #137 (line in Coconut source)
    @do  #138 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #139 (line in Coconut source)
    async def example() -> T.Any:  #139 (line in Coconut source)
        a, b = await freeVar, await freeVar  #140 (line in Coconut source)
        general = _fun(UVar(a), UVar(a))  #141 (line in Coconut source)
        results = [  #142 (line in Coconut source)
            await subsumes(_int, UVar(b)), await subsumes(general, _fun(_int, _int)),  #143 (line in Coconut source)
            await subsumes(general, _fun(_int, _bool)), await subsumes(UVar(b), UVar(b)),  #144 (line in Coconut source)
            await subsumes(_int, _fun(_int, _int))]  #145 (line in Coconut source)
        return fmap(lambda t: (results, t), applyBindings(general))  #147 (line in Coconut source)


    assert run(example()) == Right(([False, True, False, True, False], _fun(_int, _int)))  #149 (line in Coconut source)



@each_monad  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
def test_freshen(run: T.Any) -> None:  #153 (line in Coconut source)
    @do  #154 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #155 (line in Coconut source)
    async def example() -> T.Any:  #155 (line in Coconut source)
        a = await freeVar  #156 (line in Coconut source)
        b = await newVar(_con("List", UVar(a)))  #157 (line in Coconut source)
        old = _fun(UVar(a), UVar(b))  #158 (line in Coconut source)
        new = await freshen(old)  #159 (line in Coconut source)
        await unify(new, _fun(_int, _con("List", _int)))  #160 (line in Coconut source)
        pair = await freshenAll([UVar(a), UVar(a), UVar(b)])  #161 (line in Coconut source)
        return pure((  #162 (line in Coconut source)
            await applyBindings(new),  #163 (line in Coconut source)
            (await applyBindings(old)) == _fun(UVar(a), _con("List", UVar(a))),  #164 (line in Coconut source)
            pair[0] == pair[1] != UVar(a), len(await getFreeVarsAll([old, *pair])),  #165 (line in Coconut source)
            (await getFreeVars(old)) == [a,], await getFreeVars(new)))  #166 (line in Coconut source)


    assert run(example()) == Right(  #169 (line in Coconut source)
        (_fun(_int, _con("List", _int)), True, True, 2, True, []))  #170 (line in Coconut source)



@each_monad  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
def test_pruning(run: T.Any) -> None:  #175 (line in Coconut source)
    @do  #176 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #177 (line in Coconut source)
    async def example() -> T.Any:  #177 (line in Coconut source)
        a = await newVar(_int)  #178 (line in Coconut source)
        b = await newVar(UVar(a))  #179 (line in Coconut source)
        c = await newVar(UVar(b))  #180 (line in Coconut source)
        semi, full = await semiprune(UVar(c)), await fullprune(UVar(c))  #181 (line in Coconut source)
        now = await lookupVar(c)  #182 (line in Coconut source)
        d = await freeVar  #183 (line in Coconut source)
        await bindVar(d, _fun(UVar(c), UVar(d)))  #184 (line in Coconut source)
        e = await freeVar  #185 (line in Coconut source)
        return pure((  #186 (line in Coconut source)
            semi == UVar(a), full, now, await occursIn(e, UVar(c)),  #187 (line in Coconut source)
            await occursIn(e, _fun(UVar(c), UVar(e)))))  #188 (line in Coconut source)


    assert run(example()) == Right((True, _int, Just(_int), False, True))  #191 (line in Coconut source)



def test_terms() -> None:  #194 (line in Coconut source)
    term = _fun(UVar(1), _con("P", UVar(2), _int))  #195 (line in Coconut source)
    assert term.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == _fun(UVar(2), _con("P", UVar(3), _int))  #196 (line in Coconut source)
    assert term.__bind__(lambda n: _bool if n == 1 else UVar(n)) == _fun(  #197 (line in Coconut source)
        _bool, _con("P", UVar(2), _int))  #198 (line in Coconut source)
    assert (toList(term), toList(_int)) == ([1, 2], [])  #200 (line in Coconut source)
    assert freeze(term) == nothing  #201 (line in Coconut source)
    closed = _fun(_int, _con("P", _bool))  #202 (line in Coconut source)
    frozen = Fix(Fun(Fix(Con("Int", [])), Fix(Con("P", [Fix(Con("Bool", [])),]))))  #203 (line in Coconut source)
    assert freeze(closed) == Just(frozen) and unfreeze(frozen) == closed  #204 (line in Coconut source)
    assert show(_fun(UVar(IntVar(3)), _int)) == 'Fun (IntVar 3) (Con "Int" [])'  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_terms)  #194 (line in Coconut source)


class Record(_coconut.NamedTuple("Record", [("fields", 'T.Mapping[str, T.Any]')])):  #208 (line in Coconut source)
    """A record that matches one with more fields."""  #209 (line in Coconut source)

    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('fields',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        fields: T.Mapping[str, T.Any]  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Record:  #211 (line in Coconut source)
        return Record({k: func(v) for k, v in self.fields.items()})  #212 (line in Coconut source)


    @_coconut_tco  #214 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #214 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Record, traverse(func, self.fields))  #215 (line in Coconut source)


    @_coconut_tco  #217 (line in Coconut source)
    def __toList__(self) -> _coconut.typing.Sequence[T.Any]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(list)(self.fields.values())  #217 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def __zipMatch__(self, other: Record) -> Maybe[Record]:  #219 (line in Coconut source)
        _coconut_where_mine_0, _coconut_where_theirs_0 = self.fields, other.fields  #226 (line in Coconut source)


        return _coconut_tail_call_of(Just)(Record({  #220 (line in Coconut source)
            k: Right((_coconut_where_mine_0[k], _coconut_where_theirs_0[k])) if k in _coconut_where_mine_0 and k in _coconut_where_theirs_0 else Left(  #221 (line in Coconut source)
                _coconut_where_mine_0.get(k, _coconut_where_theirs_0.get(k)))  #222 (line in Coconut source)
            for k in [*_coconut_where_mine_0, *(k for k in _coconut_where_theirs_0 if k not in _coconut_where_mine_0)]}))  #224 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #226 (line in Coconut source)

def test_matching() -> None:  #229 (line in Coconut source)
    assert zipMatch([1, 2], [3, 4]) == Just([Right((1, 3)), Right((2, 4))])  #230 (line in Coconut source)
    assert zipMatch([1,], [1, 2]) == nothing == zipMatch([1,], (1,))  #231 (line in Coconut source)
    assert zipMatch({"a": 1, "b": 2}, {"b": 3, "a": 4}) == Just(  #232 (line in Coconut source)
        {"a": Right((1, 4)), "b": Right((2, 3))})  #233 (line in Coconut source)
    assert zipMatch({"a": 1}, {"b": 1}) == nothing  #235 (line in Coconut source)
    run = _RUNNERS["IntVar"]  #236 (line in Coconut source)

    @do  #238 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #239 (line in Coconut source)
    async def example() -> T.Any:  #239 (line in Coconut source)
        a = await freeVar  #240 (line in Coconut source)
        both = await unify(  #241 (line in Coconut source)
            UTerm(Record({"x": _int, "y": UVar(a)})),  #242 (line in Coconut source)
            UTerm(Record({"y": _bool, "z": _int})))  #243 (line in Coconut source)
        return applyBindings(both)  #245 (line in Coconut source)


    assert run(example()) == Right(UTerm(Record({"x": _int, "y": _bool, "z": _int})))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matching)  #229 (line in Coconut source)


def test_states() -> None:  #250 (line in Coconut source)
    @do  #251 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #252 (line in Coconut source)
    async def example() -> T.Any:  #252 (line in Coconut source)
        a = await freeVar  #253 (line in Coconut source)
        await bindVar(a, _int)  #254 (line in Coconut source)
        return freeVar  #255 (line in Coconut source)


    result, state = runIdentity(runIntBindingT(example()))  #257 (line in Coconut source)
    assert (result, state.nextFreeVar) == (IntVar(1), 2)  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        state.varBindings  #260 (line in Coconut source)
        == {0: _int}  #261 (line in Coconut source)
        == runIdentity(execIntBindingT(example())).varBindings)  #262 (line in Coconut source)
    assert show(state) == (  #264 (line in Coconut source)
        'IntBindingState { nextFreeVar = 2, varBindings = fromList [(0,Con "Int" [])]}')  #265 (line in Coconut source)
    assert repr(runSTBinding(freeVar)) == "STVar 0"  #267 (line in Coconut source)
    many = reduce(  #268 (line in Coconut source)
        lambda m, _: m.__bind__(const(freeVar)), range(3000), IntBindingT.resolve(freeVar))  #269 (line in Coconut source)
    assert runIdentity(evalIntBindingT(many)) == IntVar(3000)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_states)  #250 (line in Coconut source)


def test_search() -> None:  #274 (line in Coconut source)
    """Each branch of a search has its own bindings."""  #275 (line in Coconut source)
    edges = [("a", "b"), ("b", "c"), ("c", "d")]  #276 (line in Coconut source)
    atom = _con  #277 (line in Coconut source)

    @_coconut_tco  #279 (line in Coconut source)
    def one_of(terms: _coconut.typing.Sequence[T.Any]) -> T.Any:  #279 (line in Coconut source)
        return _coconut_tail_call_of(reduce)(alt, terms)  #279 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(one_of, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #279 (line in Coconut source)


    @_coconut_tco  #281 (line in Coconut source)
    def edge(x: T.Any, y: T.Any) -> T.Any:  #281 (line in Coconut source)
        return _coconut_tail_call_of(one_of)([  #282 (line in Coconut source)
            runExceptT(unify(_fun(x, y), _fun(atom(a), atom(b)))).__bind__(_only_right)  #283 (line in Coconut source)
            for a, b in edges])  #284 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(edge, None, lambda: {"T": lambda: T})  #281 (line in Coconut source)


    @do  #287 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #288 (line in Coconut source)
    async def path(x: T.Any, y: T.Any) -> T.Any:  #288 (line in Coconut source)
        z = await freeVar  #289 (line in Coconut source)
        await edge(x, UVar(z))  #290 (line in Coconut source)
        return one_of([  #291 (line in Coconut source)
            IntBindingT.resolve(runExceptT(unify(UVar(z), y)).__bind__(_only_right)),  #292 (line in Coconut source)
            path(UVar(z), y)])  #293 (line in Coconut source)


    @do  #296 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #297 (line in Coconut source)
    async def reachable() -> T.Any:  #297 (line in Coconut source)
        end = await freeVar  #298 (line in Coconut source)
        await path(atom("b"), UVar(end))  #299 (line in Coconut source)
        return fmap(((lambda _coconut_obj: _coconut_obj.x.term.name) if TYPE_CHECKING else _coconut.operator.attrgetter("x.term.name")), runExceptT(applyBindings(UVar(end))))  #300 (line in Coconut source)


    assert observeAll(evalIntBindingT(reachable())) == ["c", "d"]  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_search)  #274 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _only_right(result: T.Any) -> T.Any:  #305 (line in Coconut source)
    if (isinstance)(result, Right):  #306 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result.x)  #306 (line in Coconut source)
    return empty  #306 (line in Coconut source)


# Type inference:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_right)  #305 (line in Coconut source)


class _coconut_union_Expr(_coconut.union_base):  #312 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    if TYPE_CHECKING:  #312 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Var], _coconut.typing.Type[Lam], _coconut.typing.Type[App], _coconut.typing.Type[Let], _coconut.typing.Type[Lit]], ...]]'  #312 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #312 (line in Coconut source)
    else:  #312 (line in Coconut source)
        _coconut_union_variants = ('Var', 'Lam', 'App', 'Let', 'Lit')  #312 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Expr = _coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #312 (line in Coconut source)
class Var(_coconut_union_Expr, _coconut.NamedTuple("Var", [("name", 'str')]), _coconut.union_variant):  #313 (line in Coconut source)
    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('name',)  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        name: str  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #313 (line in Coconut source)
class Lam(_coconut_union_Expr, _coconut.NamedTuple("Lam", [("param", 'str'), ("body", 'Expr')]), _coconut.union_variant):  #314 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('param', 'body')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        param: str  #314 (line in Coconut source)
        body: Expr  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (param, body,) = _coconut.data_field_getters(2)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('param', 'body'))  #314 (line in Coconut source)
class App(_coconut_union_Expr, _coconut.NamedTuple("App", [("func", 'Expr'), ("arg", 'Expr')]), _coconut.union_variant):  #315 (line in Coconut source)
    __slots__ = ()  #315 (line in Coconut source)
    _coconut_is_data = True  #315 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #315 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #315 (line in Coconut source)
    def __eq__(self, other):  #315 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #315 (line in Coconut source)
    def __hash__(self):  #315 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        func: Expr  #315 (line in Coconut source)
        arg: Expr  #315 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #315 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #315 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #315 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #315 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #315 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #315 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #315 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #315 (line in Coconut source)
class Let(_coconut_union_Expr, _coconut.NamedTuple("Let", [("name", 'str'), ("bound", 'Expr'), ("body", 'Expr')]), _coconut.union_variant):  #316 (line in Coconut source)
    __slots__ = ()  #316 (line in Coconut source)
    _coconut_is_data = True  #316 (line in Coconut source)
    __match_args__ = ('name', 'bound', 'body')  #316 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #316 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #316 (line in Coconut source)
    def __eq__(self, other):  #316 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #316 (line in Coconut source)
    def __hash__(self):  #316 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #316 (line in Coconut source)
    if not TYPE_CHECKING:  #316 (line in Coconut source)
        name: str  #316 (line in Coconut source)
        bound: Expr  #316 (line in Coconut source)
        body: Expr  #316 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #316 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #316 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #316 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #316 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #316 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, bound, body,) = _coconut.data_field_getters(3)  #316 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #316 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'bound', 'body'))  #316 (line in Coconut source)
class Lit(_coconut_union_Expr, _coconut.NamedTuple("Lit", [("n", 'int')]), _coconut.union_variant):  #317 (line in Coconut source)
    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('n',)  #317 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        n: int  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #317 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    Expr: _coconut.typing.TypeAlias = Var | Lam | App | Let | Lit  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Var, Lam, App, Let, Lit)  #312 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #312 (line in Coconut source)
    Expr = _coconut_union_Expr  #312 (line in Coconut source)

if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def _infer(e: Expr) -> T.Any:  #320 (line in Coconut source)
        """The type of an expression. The environment has a function to each name's type."""  #320 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #320 (line in Coconut source)
            if _coconut.isinstance(e, Lit) or _coconut.isinstance(e, Var) or _coconut.isinstance(e, Lam) or _coconut.isinstance(e, App) or _coconut.isinstance(e, Let):  #320 (line in Coconut source)
                pass  #320 (line in Coconut source)
            else:  #320 (line in Coconut source)
                _coconut.match_must_be_total(e)  #320 (line in Coconut source)
        if _coconut.isinstance(e, Lit):  #323 (line in Coconut source)
            return pure(_int)  #323 (line in Coconut source)
        if _coconut.isinstance(e, Var):  #324 (line in Coconut source)
            _coconut_case_name_0 = e.name  #324 (line in Coconut source)
            return ask.__bind__(  #325 (line in Coconut source)
                lambda env: env[_coconut_case_name_0]() if _coconut_case_name_0 in env else throwError(f"{_coconut_case_name_0} isn't defined"))  #326 (line in Coconut source)
        if _coconut.isinstance(e, Lam):  #328 (line in Coconut source)
            param = e.param  #328 (line in Coconut source)
            _coconut_case_body_0 = e.body  #328 (line in Coconut source)
            return _infer_lambda(param, _coconut_case_body_0)  #328 (line in Coconut source)
        if _coconut.isinstance(e, App):  #329 (line in Coconut source)
            func = e.func  #329 (line in Coconut source)
            arg = e.arg  #329 (line in Coconut source)
            return _infer_call(func, arg)  #329 (line in Coconut source)
        if _coconut.isinstance(e, Let):  #330 (line in Coconut source)
            _coconut_case_name_1 = e.name  #330 (line in Coconut source)
            bound = e.bound  #330 (line in Coconut source)
            _coconut_case_body_1 = e.body  #330 (line in Coconut source)
            return _infer(bound).__bind__(  #332 (line in Coconut source)
                lambda t: local((_coconut_complex_partial(_coconut.operator.or_, {1: _coconut_frozendict({_coconut_case_name_1: lambda: freshen(t)})}, 2, ())), _infer(_coconut_case_body_1)))  #333 (line in Coconut source)


        raise _coconut.NotImplementedError  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'T.Any'})  #320 (line in Coconut source)
    def _infer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)
        """The type of an expression. The environment has a function to each name's type."""  #320 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #320 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        if not _coconut_match_check_0:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit)):  #323 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Lit and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Lit, 'Lit', 1)  #323 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_0 = True  #323 (line in Coconut source)
            if _coconut_match_check_0:  #323 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_int)  #323 (line in Coconut source)

        if not _coconut_match_check_0:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #324 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Var and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Var, 'Var', 1)  #324 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_0 = True  #324 (line in Coconut source)
            if _coconut_match_check_0:  #324 (line in Coconut source)
                name = _coconut_match_set_name_name  #324 (line in Coconut source)

                return _coconut_tail_call_of(ask.__bind__)(  #325 (line in Coconut source)
                    lambda env: env[name]() if name in env else throwError(f"{name} isn't defined"))  #326 (line in Coconut source)

        if not _coconut_match_check_0:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Lam if TYPE_CHECKING or _coconut_type(Lam) is _coconut_type else _coconut_checkable(Lam)):  #328 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Lam and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Lam, 'Lam', 2)  #328 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_param = _coconut_match_temp_5[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_5[1]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_0 = True  #328 (line in Coconut source)
            if _coconut_match_check_0:  #328 (line in Coconut source)
                param = _coconut_match_set_name_param  #328 (line in Coconut source)
                body = _coconut_match_set_name_body  #328 (line in Coconut source)

                return _coconut_tail_call_of(_infer_lambda)(param, body)  #328 (line in Coconut source)

        if not _coconut_match_check_0:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #329 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is App and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, App, 'App', 2)  #329 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #329 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_7[1]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_0 = True  #329 (line in Coconut source)
            if _coconut_match_check_0:  #329 (line in Coconut source)
                func = _coconut_match_set_name_func  #329 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #329 (line in Coconut source)

                return _coconut_tail_call_of(_infer_call)(func, arg)  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Let if TYPE_CHECKING or _coconut_type(Let) is _coconut_type else _coconut_checkable(Let)):  #330 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Let and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, Let, 'Let', 3)  #330 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #330 (line in Coconut source)
                        _coconut_match_set_name_bound = _coconut_match_temp_9[1]  #330 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_9[2]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_0 = True  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                name = _coconut_match_set_name_name  #330 (line in Coconut source)
                bound = _coconut_match_set_name_bound  #330 (line in Coconut source)
                body = _coconut_match_set_name_body  #330 (line in Coconut source)
                # (each use of the name has variables of its own)
                return _coconut_tail_call_of(_infer(bound).__bind__)(  #332 (line in Coconut source)
                    lambda t: local((_coconut_complex_partial(_coconut.operator.or_, {1: _coconut_frozendict({name: lambda: freshen(t)})}, 2, ())), _infer(body)))  #333 (line in Coconut source)



        if _coconut_match_check_0 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _infer', _coconut_match_args, _coconut_match_kwargs)  #320 (line in Coconut source)




@do  #337 (line in Coconut source)
@_coconut_lazy_annotated  #338 (line in Coconut source)
async def _infer_lambda(param: str, body: Expr) -> T.Any:  #338 (line in Coconut source)
    var = UVar(await freeVar)  #339 (line in Coconut source)
    return fmap(_coconut_partial(_fun, var), local((_coconut_complex_partial(_coconut.operator.or_, {1: _coconut_frozendict({param: lambda: pure(var)})}, 2, ())), _infer(body)))  #340 (line in Coconut source)



@do  #343 (line in Coconut source)
@_coconut_lazy_annotated  #344 (line in Coconut source)
async def _infer_call(func: Expr, arg: Expr) -> T.Any:  #344 (line in Coconut source)
    f, x = await _infer(func), await _infer(arg)  #345 (line in Coconut source)
    result = UVar(await freeVar)  #346 (line in Coconut source)
    await unify(f, _fun(x, result))  #347 (line in Coconut source)
    return pure(result)  #348 (line in Coconut source)



@_coconut_tco  #351 (line in Coconut source)
def _type_of(e: Expr) -> T.Any:  #351 (line in Coconut source)
    return _coconut_tail_call_of(_RUNNERS["STVar"])(  #351 (line in Coconut source)
        runReaderT(_infer(e), frozendict()).__bind__(applyBindings))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #351 (line in Coconut source)


def test_type_inference() -> None:  #356 (line in Coconut source)
    identity = Lam("x", Var("x"))  #357 (line in Coconut source)
    assert _type_of(App(identity, Lit(1))) == Right(_int)  #358 (line in Coconut source)
    twice = Let("id", identity, App(App(Var("id"), Var("id")), Lit(2)))  #359 (line in Coconut source)
    assert _type_of(twice) == Right(_int)  #360 (line in Coconut source)
    kinds = _type_of(Lam("f", Lam("x", App(Var("f"), App(Var("f"), Var("x"))))))  #361 (line in Coconut source)
    _coconut_case_match_to_0 = kinds  #362 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #363 (line in Coconut source)
    if TYPE_CHECKING:  #363 (line in Coconut source)
        _coconut_match_set_name_a = _coconut.unmatched  #363 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #363 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #363 (line in Coconut source)
        _coconut_match_set_name_d = _coconut.unmatched  #363 (line in Coconut source)
        a = _coconut.unmatched  #363 (line in Coconut source)
        b = _coconut.unmatched  #363 (line in Coconut source)
        c = _coconut.unmatched  #363 (line in Coconut source)
        d = _coconut.unmatched  #363 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #363 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #363 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #363 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_11, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm)):  #363 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #363 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12[0]  #363 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Fun if TYPE_CHECKING or _coconut_type(Fun) is _coconut_type else _coconut_checkable(Fun)):  #363 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, Fun, 'Fun', 2)  #363 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #363 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #363 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[1]  #363 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_15, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))) and (_coconut.isinstance(_coconut_match_temp_16, UTerm if TYPE_CHECKING or _coconut_type(UTerm) is _coconut_type else _coconut_checkable(UTerm))):  #363 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, UTerm, 'UTerm', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                                if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None):  #363 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_17[0]  #363 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_match_temp_18[0]  #363 (line in Coconut source)
                                    if (_coconut.isinstance(_coconut_match_temp_19, Fun if TYPE_CHECKING or _coconut_type(Fun) is _coconut_type else _coconut_checkable(Fun))) and (_coconut.isinstance(_coconut_match_temp_20, Fun if TYPE_CHECKING or _coconut_type(Fun) is _coconut_type else _coconut_checkable(Fun))):  #363 (line in Coconut source)
                                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, Fun, 'Fun', 2)  #363 (line in Coconut source)
                                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Fun, 'Fun', 2)  #363 (line in Coconut source)
                                        if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #363 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_21[0]  #363 (line in Coconut source)
                                            _coconut_match_set_name_b = _coconut_match_temp_21[1]  #363 (line in Coconut source)
                                            _coconut_match_set_name_c = _coconut_match_temp_22[0]  #363 (line in Coconut source)
                                            _coconut_match_set_name_d = _coconut_match_temp_22[1]  #363 (line in Coconut source)
                                            _coconut_case_match_check_0 = True  #363 (line in Coconut source)
    if _coconut_case_match_check_0:  #363 (line in Coconut source)
        a = _coconut_match_set_name_a  #363 (line in Coconut source)
        b = _coconut_match_set_name_b  #363 (line in Coconut source)
        c = _coconut_match_set_name_c  #363 (line in Coconut source)
        d = _coconut_match_set_name_d  #363 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #363 (line in Coconut source)
        assert a == b == c == d and (isinstance)(a, UVar)  #364 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #365 (line in Coconut source)
        assert False, kinds  #366 (line in Coconut source)
    assert _type_of(Var("y")) == Left("y isn't defined")  #367 (line in Coconut source)
    assert (isinstance)(_type_of(App(Lit(1), Lit(2))), Left)  #368 (line in Coconut source)
    # (f f would need a type that's inside of itself)
    assert (isinstance)(_type_of(Lam("f", App(Var("f"), Var("f")))), Left)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_type_inference)  #356 (line in Coconut source)


def test_monads() -> None:  #373 (line in Coconut source)
    assert evalIntBindingT(pure(1)) == pure(1) and runSTBinding(pure(2)) == 2  #374 (line in Coconut source)
    assert runIdentity(evalIntBindingT(freeVar.__bind__(lookupVar))) == nothing  #375 (line in Coconut source)
    assert (isinstance)(STBinding.resolve(freeVar), STBinding)  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monads)  #373 (line in Coconut source)
