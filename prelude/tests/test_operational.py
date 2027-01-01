#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d0e7df0

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_operational.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Operational."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import lift  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import seqM  #5 (line in Coconut source)
from prelude.base.types import Unit  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.Control.Monad import replicateM_  #9 (line in Coconut source)
from prelude.Control.Monad.Operational import Program  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import ProgramT  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import ProgramView  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import Return  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import Then  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import interpretWithMonad  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import interpretWithMonadT  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import liftProgram  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import mapInstr  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import singleton  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import unviewT  #10 (line in Coconut source)
from prelude.Control.Monad.Operational import view  #10 (line in Coconut source)
from prelude.Control.Monad.State import execState  #24 (line in Coconut source)
from prelude.Control.Monad.State import get  #24 (line in Coconut source)
from prelude.Control.Monad.State import modify  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #25 (line in Coconut source)


class _coconut_union_StackInstr(_coconut.union_base):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Push], _coconut.typing.Type[Pop]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StackInstr]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Push', 'Pop')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StackInstr = _coconut.class_named(_coconut_py_str('StackInstr'))(_coconut_union_StackInstr)  #28 (line in Coconut source)
class Push(_coconut_union_StackInstr, _coconut.NamedTuple("Push", [("x", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('x',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        x: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #29 (line in Coconut source)
class Pop(_coconut_union_StackInstr, _coconut.collections.namedtuple("Pop", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #28 (line in Coconut source)
    StackInstr: _coconut.typing.TypeAlias = Push | Pop  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_StackInstr.__union_variants__ = (Push, Pop)  #28 (line in Coconut source)
    _coconut_union_StackInstr.__union__ = _coconut_union_StackInstr  #28 (line in Coconut source)
    StackInstr = _coconut_union_StackInstr  #28 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def push(x: int) -> Program[StackInstr, Unit]:  #33 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(Push(x))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #33 (line in Coconut source)


pop: Program[StackInstr, int] = singleton(Pop())  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@do  #39 (line in Coconut source)
@_coconut_lazy_annotated  #40 (line in Coconut source)
async def add() -> Program[StackInstr, Unit]:  #40 (line in Coconut source)
    x = await pop  #41 (line in Coconut source)
    y = await pop  #42 (line in Coconut source)
    return push(x + y)  #43 (line in Coconut source)



if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def interpret(program: ProgramView, stack: _coconut.typing.Sequence[int]) -> _coconut.typing.Sequence[int]:  #46 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Return, 'Return', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Then, 'Then', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Then, 'Then', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut.isinstance(program, Return):  #48 (line in Coconut source)
            return stack  #48 (line in Coconut source)
        if _coconut.isinstance(program, Then) and _coconut.bool():  #49 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Then)(program))[0]  #49 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Push)  #49 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0.x  #49 (line in Coconut source)
            _coconut_case_k_0 = _coconut.data_fields_tuple(_coconut.fields_of(Then)(program))[1]  #49 (line in Coconut source)
            return interpret(view(_coconut_case_k_0(())), [_coconut_case_x_0, *stack])  #49 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #50 (line in Coconut source)
        _coconut_case_item_1 = stack  #50 (line in Coconut source)
        if _coconut.isinstance(program, Then) and _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Then)(program))[0]  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Pop)  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #50 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #50 (line in Coconut source)
            _coconut_case_k_1 = _coconut.data_fields_tuple(_coconut.fields_of(Then)(program))[1]  #50 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)
            _coconut_case_stack_0 = _coconut.list(_coconut_case_item_1)[1:]  #50 (line in Coconut source)
            return interpret(view(_coconut_case_k_1(_coconut_case_x_1)), _coconut_case_stack_0)  #50 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('1 program, stack', {"program": 'ProgramView', "stack": '_coconut.typing.Sequence[int]', "return": '_coconut.typing.Sequence[int]'})  #46 (line in Coconut source)
    def interpret(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

        while True:  #46 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #46 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Return if TYPE_CHECKING or _coconut_type(Return) is _coconut_type else _coconut_checkable(Return)):  #48 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, Return, 'Return', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_2  #48 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Return, 'Return', 1, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #48 (line in Coconut source)

                    return stack  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then)):  #49 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Then, 'Then', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_5  #49 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_0[0]  #49 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_0[1]  #49 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Push):  #49 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Push and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Push, 'Push', 1)  #49 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #49 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #49 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #49 (line in Coconut source)
                            _coconut_match_check_0 = None  #49 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Then, 'Then', 2, ())  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    x = _coconut_match_set_name_x  #49 (line in Coconut source)
                    k = _coconut_match_set_name_k  #49 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #49 (line in Coconut source)

                    try:  #49 (line in Coconut source)
                        _coconut_tre_check_0 = interpret is _coconut_recursive_func_0  #49 (line in Coconut source)
                    except _coconut.NameError:  #49 (line in Coconut source)
                        _coconut_tre_check_0 = False  #49 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #49 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (view(k(())), [x, *stack],), {}  #49 (line in Coconut source)
                        continue  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        return _coconut_tail_call_of(interpret)(view(k(())), [x, *stack])  #49 (line in Coconut source)


            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #50 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_8 or _coconut.isinstance(_coconut_match_temp_8, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then)))) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #50 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Then, 'Then', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #50 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #50 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_10[1]  #50 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_9)[1:]  #50 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_11, Pop):  #50 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Pop and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Pop, 'Pop', 0)  #50 (line in Coconut source)
                                _coconut_match_set_name_stack = _coconut_match_temp_12  #50 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #50 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                        _coconut_match_check_0 = True  #50 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #50 (line in Coconut source)
                            _coconut_match_check_0 = None  #50 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Then, 'Then', 2, ())  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    k = _coconut_match_set_name_k  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #50 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Then(Pop(), k), [x] + stack)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                    try:  #50 (line in Coconut source)
                        _coconut_tre_check_0 = interpret is _coconut_recursive_func_0  #50 (line in Coconut source)
                    except _coconut.NameError:  #50 (line in Coconut source)
                        _coconut_tre_check_0 = False  #50 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #50 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (view(k(x)), stack,), {}  #50 (line in Coconut source)
                        continue  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        return _coconut_tail_call_of(interpret)(view(k(x)), stack)  #50 (line in Coconut source)




            if not _coconut_match_check_0:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def interpret', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #46 (line in Coconut source)
            return None  #46 (line in Coconut source)

    _coconut_recursive_func_0 = interpret  #46 (line in Coconut source)



def first_instr(program: T.Any) -> T.Any:  #53 (line in Coconut source)
    _coconut_case_match_to_0 = view(program)  #54 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_match_set_name_instr = _coconut.unmatched  #55 (line in Coconut source)
        instr = _coconut.unmatched  #55 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then)):  #55 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Then, 'Then', 2)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #55 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut_match_temp_14[0]  #55 (line in Coconut source)
            _coconut_case_match_check_0 = True  #55 (line in Coconut source)
    if _coconut_case_match_check_0:  #55 (line in Coconut source)
        instr = _coconut_match_set_name_instr  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
        return instr  #55 (line in Coconut source)
    return None  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first_instr)  #53 (line in Coconut source)


def test_interpret() -> None:  #59 (line in Coconut source)
    assert interpret(view(add()), [2, 3]) == [5,]  #60 (line in Coconut source)
    assert interpret(view((seqM)((seqM)(push(1), push(2)), add())), [7,]) == [3, 7]  #61 (line in Coconut source)
    assert interpret(view(replicateM_(20000, (seqM)(push(1), add()))), [0,]) == [20000,]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interpret)  #59 (line in Coconut source)


def test_view() -> None:  #65 (line in Coconut source)
    assert view(pure(3)) == Return(3)  #66 (line in Coconut source)
    _coconut_case_match_to_1 = view(add())  #67 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_match_set_name_instr = _coconut.unmatched  #68 (line in Coconut source)
        _coconut_match_set_name_k = _coconut.unmatched  #68 (line in Coconut source)
        instr = _coconut.unmatched  #68 (line in Coconut source)
        k = _coconut.unmatched  #68 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Then if TYPE_CHECKING or _coconut_type(Then) is _coconut_type else _coconut_checkable(Then)):  #68 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_1, Then, 'Then', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #68 (line in Coconut source)
            _coconut_match_set_name_instr = _coconut_match_temp_15[0]  #68 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_15[1]  #68 (line in Coconut source)
            _coconut_case_match_check_1 = True  #68 (line in Coconut source)
    if _coconut_case_match_check_1:  #68 (line in Coconut source)
        instr = _coconut_match_set_name_instr  #68 (line in Coconut source)
        k = _coconut_match_set_name_k  #68 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #68 (line in Coconut source)
        assert instr == Pop()  #69 (line in Coconut source)
        assert first_instr(k(1)) == Pop()  #70 (line in Coconut source)
        assert first_instr(k(1).__bind__(lambda _: push(9))) == Pop()  #71 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #72 (line in Coconut source)
        assert False  #73 (line in Coconut source)
    assert first_instr(unviewT(view(push(4)))) == Push(4)  #74 (line in Coconut source)
    assert interpret(fmap(lambda x: x, view(add())), [2, 3]) == [5,]  #75 (line in Coconut source)
    assert interpret(view(add()).__bind__(lambda _: view(push(1))), [2, 3]) == [1, 5]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_view)  #65 (line in Coconut source)


def test_interpretWithMonad() -> None:  #79 (line in Coconut source)
    log = interpretWithMonad(  #80 (line in Coconut source)
        lambda instr: (seqM)(modify(lambda xs: [*xs, show(instr)]), pure(1)), add())  #81 (line in Coconut source)
    assert execState(log, []) == ["Pop", "Pop", "Push 2"]  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interpretWithMonad)  #79 (line in Coconut source)


def test_programT() -> None:  #86 (line in Coconut source)
    @do  #87 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ProgramT": lambda: not TYPE_CHECKING and ProgramT, "StackInstr": lambda: not TYPE_CHECKING and StackInstr, "T": lambda: not TYPE_CHECKING and T, "int": lambda: not TYPE_CHECKING and int})  #88 (line in Coconut source)
    async def counted() -> ProgramT[StackInstr, T.Any, int]:  #88 (line in Coconut source)
        await lift(modify(lambda x: x + 1))  #89 (line in Coconut source)
        x = await pop  #90 (line in Coconut source)
        await lift(modify(lambda n: n * x))  #91 (line in Coconut source)
        await liftProgram(add())  #92 (line in Coconut source)
        return lift(get)  #93 (line in Coconut source)


    assert runStateT(interpretWithMonadT(lambda _: pure(5), counted()), 1) == pure((10, 10))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programT)  #86 (line in Coconut source)


def test_mapInstr() -> None:  #98 (line in Coconut source)
    doubled = mapInstr(  #99 (line in Coconut source)
        lambda instr: Push(instr.x * 2) if (_coconut.isinstance)(instr, Push) else instr,  #100 (line in Coconut source)
        (seqM)((seqM)(push(1), push(2)), add()))  #101 (line in Coconut source)
    assert interpret(view(doubled), []) == [12,]  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapInstr)  #98 (line in Coconut source)
