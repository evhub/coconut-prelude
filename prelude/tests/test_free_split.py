#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5289fb0e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_free_split.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Free and Data.List.Split."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.foldable import forM_  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.Control.Monad.State import State  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #11 (line in Coconut source)
import prelude.Control.Monad.Writer as W  #12 (line in Coconut source)
from prelude.Control.Monad.Free import Free  #13 (line in Coconut source)
from prelude.Control.Monad.Free import Pure  #13 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #13 (line in Coconut source)
from prelude.Control.Monad.Free import resume  #13 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #13 (line in Coconut source)
from prelude.Control.Monad.Free import iterM  #13 (line in Coconut source)
from prelude.Control.Monad.Free import iter  #13 (line in Coconut source)
from prelude.Control.Monad.Free import retract  #13 (line in Coconut source)
from prelude.Control.Monad.Free import hoistFree  #13 (line in Coconut source)
from prelude.Data.List.Split import split  #24 (line in Coconut source)
from prelude.Data.List.Split import oneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import onSublist  #24 (line in Coconut source)
from prelude.Data.List.Split import whenElt  #24 (line in Coconut source)
from prelude.Data.List.Split import dropDelims  #24 (line in Coconut source)
from prelude.Data.List.Split import keepDelimsL  #24 (line in Coconut source)
from prelude.Data.List.Split import keepDelimsR  #24 (line in Coconut source)
from prelude.Data.List.Split import condense  #24 (line in Coconut source)
from prelude.Data.List.Split import dropInitBlank  #24 (line in Coconut source)
from prelude.Data.List.Split import dropFinalBlank  #24 (line in Coconut source)
from prelude.Data.List.Split import dropInnerBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import dropBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import startsWith  #24 (line in Coconut source)
from prelude.Data.List.Split import endsWith  #24 (line in Coconut source)
from prelude.Data.List.Split import splitOn  #24 (line in Coconut source)
from prelude.Data.List.Split import splitOneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import splitWhen  #24 (line in Coconut source)
from prelude.Data.List.Split import endBy  #24 (line in Coconut source)
from prelude.Data.List.Split import endByOneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import wordsBy  #24 (line in Coconut source)
from prelude.Data.List.Split import linesBy  #24 (line in Coconut source)
from prelude.Data.List.Split import chunksOf  #24 (line in Coconut source)
from prelude.Data.List.Split import splitPlaces  #24 (line in Coconut source)
from prelude.Data.List.Split import splitPlacesBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import divvy  #24 (line in Coconut source)


# A small teletype language


class Say(_coconut.NamedTuple("Say", [("msg", 'str'), ("next", 'T.Any')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('msg', 'next')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        msg: str  #56 (line in Coconut source)
        next: T.Any  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg, next,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Say:  #57 (line in Coconut source)
        return Say(self.msg, func(self.next))  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg', 'next'))  #57 (line in Coconut source)

class Ask(_coconut.NamedTuple("Ask", [("cont", 'T.Any')])):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('cont',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        cont: T.Any  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Ask:  #61 (line in Coconut source)
        return Ask(_coconut_base_compose(self.cont, (func, 0, False)))  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cont',))  #61 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def say(msg: str) -> T.Any:  #64 (line in Coconut source)
    return _coconut_tail_call_of(liftF)(Say(msg, ()))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(say)  #64 (line in Coconut source)


ask: T.Any = liftF(Ask(ident))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@do  #70 (line in Coconut source)
def greeter() -> T.Any:  #71 (line in Coconut source)
    name = yield ask  #72 (line in Coconut source)
    yield say("hello " + name)  #73 (line in Coconut source)
    other = yield ask  #74 (line in Coconut source)
    yield say("bye " + other)  #75 (line in Coconut source)
    return len(name)  #76 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(greeter)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def to_state(instr: T.Any) -> State:  #79 (line in Coconut source)
    """Run instructions against (inputs, outputs)."""  #80 (line in Coconut source)
    _coconut_case_match_to_0 = instr  #81 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_sentinel  #82 (line in Coconut source)
        _coconut_match_set_name_nxt = _coconut_sentinel  #82 (line in Coconut source)
        msg = _coconut_sentinel  #82 (line in Coconut source)
        nxt = _coconut_sentinel  #82 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Say):  #82 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Say and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Say, 'Say', 2)  #82 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #82 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_match_temp_0[0]  #82 (line in Coconut source)
            _coconut_match_set_name_nxt = _coconut_match_temp_0[1]  #82 (line in Coconut source)
            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_0:  #82 (line in Coconut source)
        msg = _coconut_match_set_name_msg  #82 (line in Coconut source)
        nxt = _coconut_match_set_name_nxt  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
        return _coconut_tail_call_of(State)(lambda s: (nxt, (s[0], s[1] + [msg,])))  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #84 (line in Coconut source)
            cont = _coconut_sentinel  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ask):  #84 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Ask and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Ask, 'Ask', 1)  #84 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_1[0]  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0:  #84 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            return _coconut_tail_call_of(State)(lambda s: (cont(s[0][0]), (s[0][1:], s[1])))  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Say) or _coconut.isinstance(_coconut_case_match_to_0, Ask):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)
            try: assert not _coconut.isinstance(instr, (Say, Ask))  #81 (line in Coconut source)
            finally: pass  #81 (line in Coconut source)

    raise TypeError(instr)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_state)  #79 (line in Coconut source)


def test_Free_interpreters() -> None:  #89 (line in Coconut source)
    assert runState(foldFree(to_state, greeter()), (["ann", "bob"], [])) == (  #90 (line in Coconut source)
        3, ([], ["hello ann", "bye bob"]))  #91 (line in Coconut source)

    # iter folds with a pure algebra: count the instructions
    def count_instrs(instr: T.Any) -> int:  #95 (line in Coconut source)
        _coconut_case_match_to_1 = instr  #96 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #97 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #97 (line in Coconut source)
            n = _coconut_sentinel  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Say):  #97 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Say and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, Say, 'Say', 2)  #97 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_2[1]  #97 (line in Coconut source)
                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_1:  #97 (line in Coconut source)
            n = _coconut_match_set_name_n  #97 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
            return n + 1  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #99 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #99 (line in Coconut source)
                cont = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Ask):  #99 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Ask and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Ask, 'Ask', 1)  #99 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #99 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_3[0]  #99 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_case_match_check_1:  #99 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #99 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #99 (line in Coconut source)
                return cont("someone") + 1  #100 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Say) or _coconut.isinstance(_coconut_case_match_to_1, Ask):  #96 (line in Coconut source)
                    _coconut.match_already_handled()  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #96 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #96 (line in Coconut source)
                try: assert not _coconut.isinstance(instr, (Say, Ask))  #96 (line in Coconut source)
                finally: pass  #96 (line in Coconut source)

        raise TypeError(instr)  #101 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_instrs, None, lambda: {"T": lambda: T, "int": lambda: int})  #95 (line in Coconut source)


    assert iter(count_instrs, fmap(lambda _: 0, greeter())) == 4  #103 (line in Coconut source)

    # iterM into Writer
    @_coconut_tco  #106 (line in Coconut source)
    def to_writer(instr: T.Any) -> T.Any:  #106 (line in Coconut source)
        _coconut_case_match_to_2 = instr  #107 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #108 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_set_name_nxt = _coconut_sentinel  #108 (line in Coconut source)
            msg = _coconut_sentinel  #108 (line in Coconut source)
            nxt = _coconut_sentinel  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Say):  #108 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Say and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, Say, 'Say', 2)  #108 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_4[0]  #108 (line in Coconut source)
                _coconut_match_set_name_nxt = _coconut_match_temp_4[1]  #108 (line in Coconut source)
                _coconut_case_match_check_2 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_2:  #108 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #108 (line in Coconut source)
            nxt = _coconut_match_set_name_nxt  #108 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #108 (line in Coconut source)
            return _coconut_tail_call_of((bind))(W.tell([msg,]), (lambda _: nxt))  #109 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #110 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #110 (line in Coconut source)
                cont = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Ask):  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Ask and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Ask, 'Ask', 1)  #110 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #110 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_5[0]  #110 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_2:  #110 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #110 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #110 (line in Coconut source)
                return _coconut_tail_call_of(cont)("w")  #111 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Say) or _coconut.isinstance(_coconut_case_match_to_2, Ask):  #107 (line in Coconut source)
                    _coconut.match_already_handled()  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #107 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #107 (line in Coconut source)
                try: assert not _coconut.isinstance(instr, (Say, Ask))  #107 (line in Coconut source)
                finally: pass  #107 (line in Coconut source)

        raise TypeError(instr)  #112 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_writer, None, lambda: {"T": lambda: T})  #106 (line in Coconut source)


    assert W.runWriter(iterM(to_writer, greeter())) == (1, ["hello w", "bye w"])  #114 (line in Coconut source)

    # retract runs a program whose instructions are actions
    assert unIO(retract(fmap(lambda x: x + 1, liftF(IO(lambda: 41))))) == 42  #117 (line in Coconut source)

    # hoistFree translates instructions
    shout = hoistFree(  #120 (line in Coconut source)
        lambda i: Say(i.msg.upper(), i.next) if (isinstance)(i, Say) else i, greeter())  #121 (line in Coconut source)
    assert runState(foldFree(to_state, shout), (["a", "b"], []))[1][1] == [  #123 (line in Coconut source)
        "HELLO A", "BYE B"]  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_interpreters)  #89 (line in Coconut source)


def test_Free_structure() -> None:  #128 (line in Coconut source)
    assert resume((bind)(pure(1), (lambda x: pure(x + 1)))) == Right(2)  #129 (line in Coconut source)
    step = resume(say("hi"))  #130 (line in Coconut source)
    assert (isinstance)(step, Left) and step.x.msg == "hi"  #131 (line in Coconut source)
    assert show(liftF(Say("x", 1))) == 'Free (Say "x" (Pure 1))'  #132 (line in Coconut source)
    assert show(Pure(3)) == "Pure 3"  #133 (line in Coconut source)
    assert Free(Say("x", Pure(1))) == liftF(Say("x", 1))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_structure)  #128 (line in Coconut source)


def test_Free_is_stack_safe() -> None:  #137 (line in Coconut source)
    long = (bind)(forM_(range(20000), lambda i: say(str(i))), (lambda _: pure("done")))  #138 (line in Coconut source)
    result, (_, out) = runState(foldFree(to_state, long), ([], []))  #139 (line in Coconut source)
    assert result == "done" and len(out) == 20000 and out[-1] == "19999"  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_is_stack_safe)  #137 (line in Coconut source)


def test_split_combinators() -> None:  #143 (line in Coconut source)
    assert split(oneOf(",;"), "a,b;c") == ["a", ",", "b", ";", "c"]  #144 (line in Coconut source)
    assert split(condense(oneOf(" ")), "a  b") == ["a", "  ", "b"]  #145 (line in Coconut source)
    assert split(keepDelimsL(oneOf("xyz")), "aazbxyzcxd") == [  #146 (line in Coconut source)
        "aa", "zb", "x", "y", "zc", "xd"]  #147 (line in Coconut source)
    assert split(keepDelimsR(oneOf("xyz")), "aazbxyzcxd") == [  #149 (line in Coconut source)
        "aaz", "bx", "y", "z", "cx", "d"]  #150 (line in Coconut source)
    assert split(onSublist("xyz"), "aazbxyzcxd") == ["aazb", "xyz", "cxd"]  #152 (line in Coconut source)
    assert split(whenElt(lambda x: x < 0), [2, 4, -3, 6, -9, 1]) == [  #153 (line in Coconut source)
        [2, 4], [-3,], [6,], [-9,], [1,]]  #154 (line in Coconut source)
    assert split(dropDelims(oneOf(":")), "::b:::a") == ["", "", "b", "", "", "a"]  #156 (line in Coconut source)
    assert split(condense(dropDelims(oneOf(":"))), "::b:::a") == ["", "b", "a"]  #157 (line in Coconut source)
    assert split(dropInnerBlanks(dropDelims(oneOf(":"))), "::b:::a") == ["", "b", "a"]  #158 (line in Coconut source)
    assert split(dropInitBlank(dropDelims(oneOf(":"))), ":a:") == ["a", ""]  #159 (line in Coconut source)
    assert split(dropFinalBlank(dropDelims(oneOf(":"))), ":a:") == ["", "a"]  #160 (line in Coconut source)
    assert split(dropBlanks(dropDelims(oneOf(":"))), "::b:::a::") == ["b", "a"]  #161 (line in Coconut source)
    assert split(startsWith("ab"), "abcabd") == ["abc", "abd"]  #162 (line in Coconut source)
    assert split(endsWith("."), "a.b.c") == ["a.", "b.", "c"]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split_combinators)  #143 (line in Coconut source)


def test_split_functions() -> None:  #166 (line in Coconut source)
    assert splitOn(",", "a,b,,c") == ["a", "b", "", "c"]  #167 (line in Coconut source)
    assert splitOn("..", "a..b...c....d..") == ["a", "b", ".c", "", "d", ""]  #168 (line in Coconut source)
    assert splitOn([0,], [1, 0, 2, 0, 0]) == [[1,], [2,], [], []]  #169 (line in Coconut source)
    assert splitOn("", "abc") == ["", "a", "b", "c"]  #170 (line in Coconut source)
    assert splitOneOf(";.,", "foo,bar;baz.glurk") == ["foo", "bar", "baz", "glurk"]  #171 (line in Coconut source)
    assert splitWhen(lambda x: x < 0, [1, 3, -4, 5, 7, -9, 0, 2]) == [[1, 3], [5, 7], [0, 2]]  #172 (line in Coconut source)
    assert endBy(";", "foo;bar;baz;") == ["foo", "bar", "baz"]  #173 (line in Coconut source)
    assert endByOneOf(";,", "foo;bar,baz;") == ["foo", "bar", "baz"]  #174 (line in Coconut source)
    assert wordsBy(lambda c: c == "x", "dogxxxcatxbirdxx") == ["dog", "cat", "bird"]  #175 (line in Coconut source)
    assert linesBy(lambda c: c == "x", "dogxxxcatxbirdxx") == [  #176 (line in Coconut source)
        "dog", "", "", "cat", "bird", ""]  #177 (line in Coconut source)
    assert chunksOf(3, "abcdefgh") == ["abc", "def", "gh"] and chunksOf(2, range(5)) == [  #179 (line in Coconut source)
        [0, 1], [2, 3], [4,]]  #180 (line in Coconut source)
    assert splitPlaces([2, 3, 4], range(1, 21)) == [[1, 2], [3, 4, 5], [6, 7, 8, 9]]  #182 (line in Coconut source)
    assert splitPlaces([4, 9], range(1, 11)) == [[1, 2, 3, 4], [5, 6, 7, 8, 9, 10]]  #183 (line in Coconut source)
    assert splitPlaces([4, 9, 3], range(1, 11)) == [[1, 2, 3, 4], [5, 6, 7, 8, 9, 10]]  #184 (line in Coconut source)
    assert splitPlacesBlanks([4, 9, 3], range(1, 11)) == [  #185 (line in Coconut source)
        [1, 2, 3, 4], [5, 6, 7, 8, 9, 10], []]  #186 (line in Coconut source)
    assert divvy(5, 5, range(1, 21)) == [  #188 (line in Coconut source)
        [1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]]  #189 (line in Coconut source)
    assert divvy(5, 2, range(1, 11)) == [  #191 (line in Coconut source)
        [1, 2, 3, 4, 5], [3, 4, 5, 6, 7], [5, 6, 7, 8, 9]]  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split_functions)  #166 (line in Coconut source)
