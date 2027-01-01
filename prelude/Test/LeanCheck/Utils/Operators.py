#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4646343

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Test/LeanCheck/Utils/Operators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Utils.Operators: properties that operators and functions often
have.

    check(isCommutative((+)))
    check(typed(isAssociative((+)), str))
    check((sorted ..> sorted) === sorted)

What these return has no types, so check uses ints for its arguments, unless
typed from Test.LeanCheck says something else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Ordering  #15 (line in Coconut source)
from prelude.base.types import EQ  #15 (line in Coconut source)
from prelude.base.types import GT  #15 (line in Coconut source)
from prelude.base.types import LT  #15 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _coconut_op_U3d_U3d_U3e  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    _Op = _coconut.TypeAliasType("_Op", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Op = _coconut_type_alias('_Op', '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', _coconut.globals())  #19 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    _Relation = _coconut.TypeAliasType("_Relation", '_coconut.typing.Callable[[T.Any, T.Any], bool]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Relation = _coconut_type_alias('_Relation', '_coconut.typing.Callable[[T.Any, T.Any], bool]', _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    _Test = _coconut.TypeAliasType("_Test", '_coconut.typing.Callable[[T.Any, T.Any], bool]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _Test = _coconut_type_alias('_Test', '_coconut.typing.Callable[[T.Any, T.Any], bool]', _coconut.globals())  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    _Test3 = _coconut.TypeAliasType("_Test3", '_coconut.typing.Callable[[T.Any, T.Any, T.Any], bool]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Test3 = _coconut_type_alias('_Test3', '_coconut.typing.Callable[[T.Any, T.Any, T.Any], bool]', _coconut.globals())  #22 (line in Coconut source)



# Combining properties:




def _coconut_op_U3d_U3d_U3d(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], bool]:  #37 (line in Coconut source)
    """
    (===) :: Eq b => (a -> b) -> (a -> b) -> a -> Bool
    -- whether two functions are equal
    """  #41 (line in Coconut source)
    return lambda x: f(x) == g(x)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #37 (line in Coconut source)


def _coconut_op_U3d_U3d_U3d_U3d(f: _Op, g: _Op) -> _Test:  #45 (line in Coconut source)
    """
    (====) :: Eq c => (a -> b -> c) -> (a -> b -> c) -> a -> b -> Bool
    -- whether two functions of two arguments are equal
    """  #49 (line in Coconut source)
    return lambda x, y: f(x, y) == g(x, y)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d_U3d)  #45 (line in Coconut source)


def _coconut_op_U26_U26_U26(p: _coconut.typing.Callable[[T.Any], bool], q: _coconut.typing.Callable[[T.Any], bool]) -> _coconut.typing.Callable[[T.Any], bool]:  #53 (line in Coconut source)
    """
    (&&&) :: (a -> Bool) -> (a -> Bool) -> a -> Bool
    """  #56 (line in Coconut source)
    return lambda x: p(x) and q(x)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U26)  #53 (line in Coconut source)


def _coconut_op_U26_U26_U26_U26(p: _Test, q: _Test) -> _Test:  #60 (line in Coconut source)
    """
    (&&&&) :: (a -> b -> Bool) -> (a -> b -> Bool) -> a -> b -> Bool
    """  #63 (line in Coconut source)
    return lambda x, y: p(x, y) and q(x, y)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U26_U26)  #60 (line in Coconut source)


def _coconut_op_U26_U26_U26_U26_U26(p: _Test3, q: _Test3) -> _Test3:  #67 (line in Coconut source)
    """
    (&&&&&) :: (a -> b -> c -> Bool) -> (a -> b -> c -> Bool) -> a -> b -> c -> Bool
    """  #70 (line in Coconut source)
    return lambda x, y, z: p(x, y, z) and q(x, y, z)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U26_U26_U26_U26_U26)  #67 (line in Coconut source)


def _coconut_op_U7c_U7c_U7c(p: _coconut.typing.Callable[[T.Any], bool], q: _coconut.typing.Callable[[T.Any], bool]) -> _coconut.typing.Callable[[T.Any], bool]:  #74 (line in Coconut source)
    """
    (|||) :: (a -> Bool) -> (a -> Bool) -> a -> Bool
    """  #77 (line in Coconut source)
    return lambda x: p(x) or q(x)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #74 (line in Coconut source)


def _coconut_op_U7c_U7c_U7c_U7c(p: _Test, q: _Test) -> _Test:  #81 (line in Coconut source)
    """
    (||||) :: (a -> b -> Bool) -> (a -> b -> Bool) -> a -> b -> Bool
    """  #84 (line in Coconut source)
    return lambda x, y: p(x, y) or q(x, y)  #85 (line in Coconut source)


# Operators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c_U7c)  #81 (line in Coconut source)


def isCommutative(op: _Op) -> _Test:  #91 (line in Coconut source)
    """
    isCommutative :: Eq b => (a -> a -> b) -> a -> a -> Bool
    """  #94 (line in Coconut source)
    return lambda x, y: op(x, y) == op(y, x)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCommutative)  #91 (line in Coconut source)


def isAssociative(op: _Op) -> _Test3:  #98 (line in Coconut source)
    """
    isAssociative :: Eq a => (a -> a -> a) -> a -> a -> a -> Bool
    """  #101 (line in Coconut source)
    return lambda x, y, z: op(x, op(y, z)) == op(op(x, y), z)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAssociative)  #98 (line in Coconut source)


def isLeftDistributiveOver(op: _Op, over: _Op) -> _Test3:  #105 (line in Coconut source)
    """
    isLeftDistributiveOver :: Eq a => (a -> a -> a) -> (a -> a -> a) -> a -> a -> a -> Bool
    """  #108 (line in Coconut source)
    return lambda x, y, z: op(x, over(y, z)) == over(op(x, y), op(x, z))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLeftDistributiveOver)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def isDistributiveOver(op: _Op, over: _Op) -> _Test3:  #112 (line in Coconut source)
    """
    isDistributiveOver :: Eq a => (a -> a -> a) -> (a -> a -> a) -> a -> a -> a -> Bool
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(isLeftDistributiveOver)(op, over)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isDistributiveOver)  #112 (line in Coconut source)


def isRightDistributiveOver(op: _Op, over: _Op) -> _Test3:  #119 (line in Coconut source)
    """
    isRightDistributiveOver :: Eq a => (a -> a -> a) -> (a -> a -> a) -> a -> a -> a -> Bool
    """  #122 (line in Coconut source)
    return lambda x, y, z: op(over(y, z), x) == over(op(y, x), op(z, x))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRightDistributiveOver)  #119 (line in Coconut source)


def isFlipped(op: _Op, flipped: _Op) -> _Test:  #126 (line in Coconut source)
    """
    isFlipped :: Eq c => (a -> b -> c) -> (b -> a -> c) -> a -> b -> Bool
    """  #129 (line in Coconut source)
    return lambda x, y: op(x, y) == flipped(y, x)  #130 (line in Coconut source)


# Relations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFlipped)  #126 (line in Coconut source)


def isTransitive(rel: _Relation) -> _Test3:  #136 (line in Coconut source)
    """
    isTransitive :: (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #139 (line in Coconut source)
    return lambda x, y, z: (_coconut_op_U3d_U3d_U3e)((rel(x, y) and rel(y, z)), rel(x, z))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTransitive)  #136 (line in Coconut source)


def isReflexive(rel: _Relation) -> _coconut.typing.Callable[[T.Any], bool]:  #143 (line in Coconut source)
    """
    isReflexive :: (a -> a -> Bool) -> a -> Bool
    """  #146 (line in Coconut source)
    return lambda x: rel(x, x)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isReflexive)  #143 (line in Coconut source)


def isIrreflexive(rel: _Relation) -> _coconut.typing.Callable[[T.Any], bool]:  #150 (line in Coconut source)
    """
    isIrreflexive :: (a -> a -> Bool) -> a -> Bool
    """  #153 (line in Coconut source)
    return lambda x: not rel(x, x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIrreflexive)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def isSymmetric(rel: _Relation) -> _Test:  #157 (line in Coconut source)
    """
    isSymmetric :: (a -> a -> Bool) -> a -> a -> Bool
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(isCommutative)(rel)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSymmetric)  #157 (line in Coconut source)


def isAntisymmetric(rel: _Relation) -> _Test:  #164 (line in Coconut source)
    """
    isAntisymmetric :: Eq a => (a -> a -> Bool) -> a -> a -> Bool
    """  #167 (line in Coconut source)
    return lambda x, y: (_coconut_op_U3d_U3d_U3e)((rel(x, y) and rel(y, x)), (x == y))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAntisymmetric)  #164 (line in Coconut source)


def isAsymmetric(rel: _Relation) -> _Test:  #171 (line in Coconut source)
    """
    isAsymmetric :: (a -> a -> Bool) -> a -> a -> Bool
    """  #174 (line in Coconut source)
    return lambda x, y: (_coconut_op_U3d_U3d_U3e)(rel(x, y), (not rel(y, x)))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAsymmetric)  #171 (line in Coconut source)


def isEquivalence(rel: _Relation) -> _Test3:  #178 (line in Coconut source)
    """
    isEquivalence :: (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #181 (line in Coconut source)
    return lambda x, y, z: (  #182 (line in Coconut source)
        isReflexive(rel)(x) and isSymmetric(rel)(x, y) and isTransitive(rel)(x, y, z))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEquivalence)  #178 (line in Coconut source)


def isPartialOrder(rel: _Relation) -> _Test3:  #187 (line in Coconut source)
    """
    isPartialOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #190 (line in Coconut source)
    return lambda x, y, z: (  #191 (line in Coconut source)
        isReflexive(rel)(x) and isAntisymmetric(rel)(x, y) and isTransitive(rel)(x, y, z))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPartialOrder)  #187 (line in Coconut source)


def isStrictPartialOrder(rel: _Relation) -> _Test3:  #196 (line in Coconut source)
    """
    isStrictPartialOrder :: (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #199 (line in Coconut source)
    return lambda x, y, z: (  #200 (line in Coconut source)
        isIrreflexive(rel)(x) and isAsymmetric(rel)(x, y) and isTransitive(rel)(x, y, z))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStrictPartialOrder)  #196 (line in Coconut source)


def isTotalOrder(rel: _Relation) -> _Test3:  #205 (line in Coconut source)
    """
    isTotalOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #208 (line in Coconut source)
    return lambda x, y, z: (  #209 (line in Coconut source)
        (rel(x, y) or rel(y, x))  #210 (line in Coconut source)
        and isAntisymmetric(rel)(x, y)  #211 (line in Coconut source)
        and isTransitive(rel)(x, y, z))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTotalOrder)  #205 (line in Coconut source)


def isStrictTotalOrder(rel: _Relation) -> _Test3:  #216 (line in Coconut source)
    """
    isStrictTotalOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
    """  #219 (line in Coconut source)
    return lambda x, y, z: (  #220 (line in Coconut source)
        (x == y or rel(x, y) or rel(y, x)) and isStrictPartialOrder(rel)(x, y, z))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStrictTotalOrder)  #216 (line in Coconut source)


def isComparison(compare: _coconut.typing.Callable[[T.Any, T.Any], Ordering]) -> _Test3:  #225 (line in Coconut source)
    """
    isComparison :: (a -> a -> Ordering) -> a -> a -> a -> Bool
    """  #228 (line in Coconut source)
    _coconut_where_same_0 = lambda x, y: compare(x, y) == EQ()  #235 (line in Coconut source)
    _coconut_where_less_0 = lambda x, y: compare(x, y) == LT()  #236 (line in Coconut source)
    _coconut_where_greater_0 = lambda x, y: compare(x, y) == GT()  #237 (line in Coconut source)


    # Functions:


    return lambda x, y, z: (  #229 (line in Coconut source)
        isEquivalence(_coconut_where_same_0)(x, y, z)  #230 (line in Coconut source)
        and isIrreflexive(_coconut_where_less_0)(x)  #231 (line in Coconut source)
        and isTransitive(_coconut_where_less_0)(x, y, z)  #232 (line in Coconut source)
        and isFlipped(_coconut_where_less_0, _coconut_where_greater_0)(x, y))  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComparison)  #225 (line in Coconut source)


def isIdempotent(f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], bool]:  #243 (line in Coconut source)
    """
    isIdempotent :: Eq a => (a -> a) -> a -> Bool
    """  #246 (line in Coconut source)
    return lambda x: f(f(x)) == f(x)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdempotent)  #243 (line in Coconut source)


def isIdentity(f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], bool]:  #250 (line in Coconut source)
    """
    isIdentity :: Eq a => (a -> a) -> a -> Bool
    """  #253 (line in Coconut source)
    return lambda x: f(x) == x  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdentity)  #250 (line in Coconut source)


def isNeverIdentity(f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], bool]:  #257 (line in Coconut source)
    """
    isNeverIdentity :: Eq a => (a -> a) -> a -> Bool
    """  #260 (line in Coconut source)
    return lambda x: f(x) != x  #261 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNeverIdentity)  #257 (line in Coconut source)


def okEq(x: T.Any, y: T.Any, z: T.Any) -> bool:  #267 (line in Coconut source)
    """
    okEq :: Eq a => a -> a -> a -> Bool
    -- whether a type's == is an equivalence, and != its opposite
    """  #271 (line in Coconut source)
    return isEquivalence((_coconut.operator.eq))(x, y, z) and (x != y) == (not x == y)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(okEq)  #267 (line in Coconut source)


def okOrd(x: T.Any, y: T.Any, z: T.Any) -> bool:  #275 (line in Coconut source)
    """
    okOrd :: Ord a => a -> a -> a -> Bool
    -- whether a type's comparisons agree, and order it
    """  #279 (line in Coconut source)
    return (  #280 (line in Coconut source)
        isTotalOrder((_coconut.operator.le))(x, y, z)  #281 (line in Coconut source)
        and isStrictTotalOrder((_coconut.operator.lt))(x, y, z)  #282 (line in Coconut source)
        and isFlipped((_coconut.operator.lt), (_coconut.operator.gt))(x, y)  #283 (line in Coconut source)
        and isFlipped((_coconut.operator.le), (_coconut.operator.ge))(x, y)  #284 (line in Coconut source)
        and (x <= y) == (x < y or x == y))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(okOrd)  #275 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def okEqOrd(x: T.Any, y: T.Any, z: T.Any) -> bool:  #289 (line in Coconut source)
    """
    okEqOrd :: (Eq a, Ord a) => a -> a -> a -> Bool
    """  #292 (line in Coconut source)
    if TYPE_CHECKING:  #293 (line in Coconut source)
        return okEq(x, y, z) and okOrd(x, y, z)  #293 (line in Coconut source)
    else:  #293 (line in Coconut source)
        _coconut_tail_operand_0 = okEq(x, y, z)  #293 (line in Coconut source)
        if not _coconut_tail_operand_0:  #293 (line in Coconut source)
            return _coconut_tail_operand_0  #293 (line in Coconut source)
        return _coconut_tail_call_of(okOrd)(x, y, z)  #293 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(okEqOrd)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def okNumNonNegative(x: T.Any, y: T.Any, z: T.Any) -> bool:  #296 (line in Coconut source)
    """
    okNumNonNegative :: (Eq a, Num a) => a -> a -> a -> Bool
    -- whether + and * are those of a semiring, with abs to go with them
    """  #300 (line in Coconut source)
    if TYPE_CHECKING:  #301 (line in Coconut source)
        return (isCommutative((_coconut.operator.add))(x, y)  #302 (line in Coconut source)
            and isCommutative((_coconut.operator.mul))(x, y)  #303 (line in Coconut source)
            and isAssociative((_coconut.operator.add))(x, y, z)  #304 (line in Coconut source)
            and isAssociative((_coconut.operator.mul))(x, y, z)  #305 (line in Coconut source)
            and isDistributiveOver((_coconut.operator.mul), (_coconut.operator.add))(x, y, z)  #306 (line in Coconut source)
            and x + 0 == x  #307 (line in Coconut source)
            and x * 1 == x  #308 (line in Coconut source)
            and isIdempotent(abs)(x))  #309 (line in Coconut source)
    else:  #306 (line in Coconut source)
        _coconut_tail_operand_1 = isCommutative((_coconut.operator.add))(x, y)  #306 (line in Coconut source)
        if not _coconut_tail_operand_1:  #306 (line in Coconut source)
            return _coconut_tail_operand_1  #306 (line in Coconut source)
        _coconut_tail_operand_1 = isCommutative((_coconut.operator.mul))(x, y)  #306 (line in Coconut source)
        if not _coconut_tail_operand_1:  #306 (line in Coconut source)
            return _coconut_tail_operand_1  #306 (line in Coconut source)
        _coconut_tail_operand_1 = isAssociative((_coconut.operator.add))(x, y, z)  #306 (line in Coconut source)
        if not _coconut_tail_operand_1:  #306 (line in Coconut source)
            return _coconut_tail_operand_1  #306 (line in Coconut source)
        _coconut_tail_operand_1 = isAssociative((_coconut.operator.mul))(x, y, z)  #306 (line in Coconut source)
        if not _coconut_tail_operand_1:  #306 (line in Coconut source)
            return _coconut_tail_operand_1  #306 (line in Coconut source)
        _coconut_tail_operand_1 = isDistributiveOver((_coconut.operator.mul), (_coconut.operator.add))(x, y, z)  #306 (line in Coconut source)
        if not _coconut_tail_operand_1:  #307 (line in Coconut source)
            return _coconut_tail_operand_1  #307 (line in Coconut source)
        _coconut_tail_operand_1 = x + 0 == x  #307 (line in Coconut source)
        if not _coconut_tail_operand_1:  #308 (line in Coconut source)
            return _coconut_tail_operand_1  #308 (line in Coconut source)
        _coconut_tail_operand_1 = x * 1 == x  #308 (line in Coconut source)
        if not _coconut_tail_operand_1:  #309 (line in Coconut source)
            return _coconut_tail_operand_1  #309 (line in Coconut source)
        return _coconut_tail_call_of(isIdempotent(abs))(x)  #309 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(okNumNonNegative)  #296 (line in Coconut source)


def okNum(x: T.Any, y: T.Any, z: T.Any) -> bool:  #313 (line in Coconut source)
    """
    okNum :: (Eq a, Num a) => a -> a -> a -> Bool
    -- whether +, *, and - are those of a ring
    """  #317 (line in Coconut source)
    return okNumNonNegative(x, y, z) and -(-x) == x and x - x == 0  #318 (line in Coconut source)


# Older names:


#: commutative :: Eq b => (a -> a -> b) -> a -> a -> Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(okNum)  #313 (line in Coconut source)


commutative = isCommutative  #325 (line in Coconut source)
#: associative :: Eq a => (a -> a -> a) -> a -> a -> a -> Bool
associative = isAssociative  #327 (line in Coconut source)
#: distributive :: Eq a => (a -> a -> a) -> (a -> a -> a) -> a -> a -> a -> Bool
distributive = isDistributiveOver  #329 (line in Coconut source)
#: symmetric2 :: Eq c => (a -> b -> c) -> (b -> a -> c) -> a -> b -> Bool
symmetric2 = isFlipped  #331 (line in Coconut source)
#: transitive :: (a -> a -> Bool) -> a -> a -> a -> Bool
transitive = isTransitive  #333 (line in Coconut source)
#: reflexive :: (a -> a -> Bool) -> a -> Bool
reflexive = isReflexive  #335 (line in Coconut source)
#: irreflexive :: (a -> a -> Bool) -> a -> Bool
irreflexive = isIrreflexive  #337 (line in Coconut source)
#: symmetric :: (a -> a -> Bool) -> a -> a -> Bool
symmetric = isSymmetric  #339 (line in Coconut source)
#: asymmetric :: (a -> a -> Bool) -> a -> a -> Bool
asymmetric = isAsymmetric  #341 (line in Coconut source)
#: antisymmetric :: Eq a => (a -> a -> Bool) -> a -> a -> Bool
antisymmetric = isAntisymmetric  #343 (line in Coconut source)
#: equivalence :: (a -> a -> Bool) -> a -> a -> a -> Bool
equivalence = isEquivalence  #345 (line in Coconut source)
#: partialOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
partialOrder = isPartialOrder  #347 (line in Coconut source)
#: strictPartialOrder :: (a -> a -> Bool) -> a -> a -> a -> Bool
strictPartialOrder = isStrictPartialOrder  #349 (line in Coconut source)
#: totalOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
totalOrder = isTotalOrder  #351 (line in Coconut source)
#: strictTotalOrder :: Eq a => (a -> a -> Bool) -> a -> a -> a -> Bool
strictTotalOrder = isStrictTotalOrder  #353 (line in Coconut source)
#: comparison :: (a -> a -> Ordering) -> a -> a -> a -> Bool
comparison = isComparison  #355 (line in Coconut source)
#: idempotent :: Eq a => (a -> a) -> a -> Bool
idempotent = isIdempotent  #357 (line in Coconut source)
#: identity :: Eq a => (a -> a) -> a -> Bool
identity = isIdentity  #359 (line in Coconut source)
#: neverIdentity :: Eq a => (a -> a) -> a -> Bool
neverIdentity = isNeverIdentity  #361 (line in Coconut source)


__all__ = [  #364 (line in Coconut source)
    "antisymmetric",  #365 (line in Coconut source)
    "associative",  #366 (line in Coconut source)
    "asymmetric",  #367 (line in Coconut source)
    "commutative",  #368 (line in Coconut source)
    "comparison",  #369 (line in Coconut source)
    "distributive",  #370 (line in Coconut source)
    "equivalence",  #371 (line in Coconut source)
    "idempotent",  #372 (line in Coconut source)
    "identity",  #373 (line in Coconut source)
    "irreflexive",  #374 (line in Coconut source)
    "isAntisymmetric",  #375 (line in Coconut source)
    "isAssociative",  #376 (line in Coconut source)
    "isAsymmetric",  #377 (line in Coconut source)
    "isCommutative",  #378 (line in Coconut source)
    "isComparison",  #379 (line in Coconut source)
    "isDistributiveOver",  #380 (line in Coconut source)
    "isEquivalence",  #381 (line in Coconut source)
    "isFlipped",  #382 (line in Coconut source)
    "isIdempotent",  #383 (line in Coconut source)
    "isIdentity",  #384 (line in Coconut source)
    "isIrreflexive",  #385 (line in Coconut source)
    "isLeftDistributiveOver",  #386 (line in Coconut source)
    "isNeverIdentity",  #387 (line in Coconut source)
    "isPartialOrder",  #388 (line in Coconut source)
    "isReflexive",  #389 (line in Coconut source)
    "isRightDistributiveOver",  #390 (line in Coconut source)
    "isStrictPartialOrder",  #391 (line in Coconut source)
    "isStrictTotalOrder",  #392 (line in Coconut source)
    "isSymmetric",  #393 (line in Coconut source)
    "isTotalOrder",  #394 (line in Coconut source)
    "isTransitive",  #395 (line in Coconut source)
    "neverIdentity",  #396 (line in Coconut source)
    "okEq",  #397 (line in Coconut source)
    "okEqOrd",  #398 (line in Coconut source)
    "okNum",  #399 (line in Coconut source)
    "okNumNonNegative",  #400 (line in Coconut source)
    "okOrd",  #401 (line in Coconut source)
    "partialOrder",  #402 (line in Coconut source)
    "reflexive",  #403 (line in Coconut source)
    "strictPartialOrder",  #404 (line in Coconut source)
    "strictTotalOrder",  #405 (line in Coconut source)
    "symmetric",  #406 (line in Coconut source)
    "symmetric2",  #407 (line in Coconut source)
    "totalOrder",  #408 (line in Coconut source)
    "transitive", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U3d_U3d_U3d_U3d", "_coconut_op_U26_U26_U26", "_coconut_op_U26_U26_U26_U26", "_coconut_op_U26_U26_U26_U26_U26", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U7c_U7c_U7c_U7c"]  #409 (line in Coconut source)
