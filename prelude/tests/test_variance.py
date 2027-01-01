#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5de5405

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/tests/test_variance.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests that types which only hold or give values are covariant: each function here
only type-checks if what it's given can be used where it's returned.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



from prelude import Either  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #7 (line in Coconut source)
from prelude.Data.DList import DList  #8 (line in Coconut source)
from prelude.Data.DList import fromList as toDList  #8 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #9 (line in Coconut source)
from prelude.Data.Graph import AcyclicSCC  #10 (line in Coconut source)
from prelude.Data.Graph import SCC  #10 (line in Coconut source)
from prelude.Data.Heap import fromList as toHeap  #11 (line in Coconut source)
from prelude.Data.Heap import Heap  #11 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #12 (line in Coconut source)
from prelude.Data.Monoid import Sum  #13 (line in Coconut source)
from prelude.Data.Sequence import fromList as toSeq  #14 (line in Coconut source)
from prelude.Data.Sequence import Seq  #14 (line in Coconut source)
from prelude.Data.Tree import Node  #15 (line in Coconut source)
from prelude.Validation import Success  #16 (line in Coconut source)
from prelude.Validation import Validation  #16 (line in Coconut source)


def maybe_(x: Maybe[int]) -> Maybe[_coconut.Union[int, str]]:  #19 (line in Coconut source)
    return x  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybe_)  #19 (line in Coconut source)


def either_(x: Either[int, bool]) -> Either[_coconut.Union[int, str], int]:  #22 (line in Coconut source)
    return x  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(either_)  #22 (line in Coconut source)


def validation(x: Validation[int, bool]) -> Validation[_coconut.Union[int, str], int]:  #25 (line in Coconut source)
    return x  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validation)  #25 (line in Coconut source)


def nonEmpty(x: NonEmpty[int]) -> NonEmpty[_coconut.Union[int, str]]:  #28 (line in Coconut source)
    return x  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmpty)  #28 (line in Coconut source)


def tree(x: Node[int]) -> Node[_coconut.Union[int, str]]:  #31 (line in Coconut source)
    return x  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #31 (line in Coconut source)


def scc(x: SCC[int]) -> SCC[_coconut.Union[int, str]]:  #34 (line in Coconut source)
    return x  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scc)  #34 (line in Coconut source)


def seq(x: Seq[int]) -> Seq[_coconut.Union[int, str]]:  #37 (line in Coconut source)
    return x  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seq)  #37 (line in Coconut source)


def dlist(x: DList[int]) -> DList[_coconut.Union[int, str]]:  #40 (line in Coconut source)
    return x  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dlist)  #40 (line in Coconut source)


def heap(x: Heap[bool]) -> Heap[int]:  #43 (line in Coconut source)
    return x  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heap)  #43 (line in Coconut source)


def identity(x: Identity[int]) -> Identity[_coconut.Union[int, str]]:  #46 (line in Coconut source)
    return x  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identity)  #46 (line in Coconut source)


def sum_(x: Sum[bool]) -> Sum[int]:  #49 (line in Coconut source)
    return x  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum_)  #49 (line in Coconut source)


def io(x: IO[int]) -> IO[_coconut.Union[int, str]]:  #52 (line in Coconut source)
    return x  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(io)  #52 (line in Coconut source)


def stm(x: STM[Just[int]]) -> STM[Maybe[_coconut.Union[int, str]]]:  #55 (line in Coconut source)
    return x  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stm)  #55 (line in Coconut source)


def test_covariant_types() -> None:  #58 (line in Coconut source)
    action = IO(lambda: 1)  #59 (line in Coconut source)
    transaction = STM.__pure__(Just(1))  #60 (line in Coconut source)
    assert maybe_(Just(1)) == Just(1)  #61 (line in Coconut source)
    assert either_(Right(True)) == Right(True)  #62 (line in Coconut source)
    assert validation(Success(True)) == Success(True)  #63 (line in Coconut source)
    assert nonEmpty(NonEmpty(1, [2,])) == NonEmpty(1, [2,])  #64 (line in Coconut source)
    assert tree(Node(1, [Node(2),])) == Node(1, [Node(2),])  #65 (line in Coconut source)
    assert scc(AcyclicSCC(1)) == AcyclicSCC(1)  #66 (line in Coconut source)
    assert seq(toSeq([1, 2])) == toSeq([1, 2])  #67 (line in Coconut source)
    assert dlist(toDList([1,])) == toDList([1,])  #68 (line in Coconut source)
    assert heap(toHeap([True,])) == toHeap([True,])  #69 (line in Coconut source)
    assert identity(Identity(1)) == Identity(1)  #70 (line in Coconut source)
    assert sum_(Sum(True)) == Sum(True)  #71 (line in Coconut source)
    assert io(action) is action  #72 (line in Coconut source)
    assert stm(transaction) is transaction  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_covariant_types)  #58 (line in Coconut source)


def test_errors_of_several_types() -> None:  #76 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def half(n: int) -> Either[str, int]:  #77 (line in Coconut source)
        if n % 2:  #77 (line in Coconut source)
            return _coconut_tail_call_of(Left)("odd")  #77 (line in Coconut source)
        return _coconut_tail_call_of(Right)(n // 2)  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(half, None, lambda: {"int": lambda: int, "Either": lambda: Either, "str": lambda: str})  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def small(n: int) -> Either[int, int]:  #79 (line in Coconut source)
        if n < 5:  #79 (line in Coconut source)
            return _coconut_tail_call_of(Right)(n)  #79 (line in Coconut source)
        return _coconut_tail_call_of(Left)(n)  #79 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(small, None, lambda: {"int": lambda: int, "Either": lambda: Either})  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def checked(n: int) -> Either[_coconut.Union[str, int], int]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(half(n).__bind__)(small)  #81 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None, lambda: {"int": lambda: int, "Either": lambda: Either, "_coconut": lambda: _coconut, "str": lambda: str})  #81 (line in Coconut source)


    assert [checked(n) for n in (3, 4, 20)] == [Left("odd"), Right(2), Left(10)]  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_of_several_types)  #76 (line in Coconut source)
