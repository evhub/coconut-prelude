#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa023850f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Express/Instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Instances: how the values of a type are compared, and what its
variables are called.

Instances are constants named ==, <=, <, and name. Python can compare most
values, so a type needs them only to do it in another way, as with
mkOrdLessEqual: whatever isn't in a list of instances is found from the type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import LT  #12 (line in Coconut source)
from prelude.base.types import GT  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Ordering  #12 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #13 (line in Coconut source)
from prelude.Data.Express.Core import typ  #13 (line in Coconut source)
from prelude.Data.Express.Core import val  #13 (line in Coconut source)
from prelude.Data.Express.Core import Value  #13 (line in Coconut source)
from prelude.Data.Express.Hole import varAsTypeOf  #14 (line in Coconut source)
from prelude.Data.Express.Name import name  #15 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #16 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #16 (line in Coconut source)
from prelude.Data.Express.Utils import mkComparisonTy  #16 (line in Coconut source)
from prelude.Data.Express.Utils import mkFunTy  #16 (line in Coconut source)
from prelude.Data.Express.Utils import typeRep  #16 (line in Coconut source)
from prelude.Data.Express.Utils import variableNamesFromTemplate  #16 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #24 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Instances = _coconut.TypeAliasType("Instances", '_coconut.typing.Iterable[Expr]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Instances = _coconut_type_alias('Instances', '_coconut.typing.Iterable[Expr]', _coconut.globals())  #28 (line in Coconut source)



# Making them:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def _comparison(op: str, func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], bool], tp: TypeForm[_coconut_typevar_A_0]) -> Expr:  #34 (line in Coconut source)
    return _coconut_tail_call_of(Value)(op, mkComparisonTy(asTypeRep(tp)), func, 2)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparison)  #34 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #38 (line in Coconut source)

def mkEq(eq: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_A_1], bool], tp: TypeForm[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[Expr]:  #38 (line in Coconut source)
    """
    mkEq :: Typeable a => (a -> a -> Bool) -> [Expr]
    """  #41 (line in Coconut source)
    return [  #42 (line in Coconut source)
        _comparison("==", eq, tp),  #43 (line in Coconut source)
        _comparison("/=", lambda x, y: not eq(x, y), tp)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEq)  #38 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)

def mkOrd(compare: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_A_2], Ordering], tp: TypeForm[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[Expr]:  #48 (line in Coconut source)
    """
    mkOrd :: Typeable a => (a -> a -> Ordering) -> [Expr]
    """  #51 (line in Coconut source)
    return [  #52 (line in Coconut source)
        _comparison("<=", lambda x, y: compare(x, y) != GT(), tp),  #53 (line in Coconut source)
        _comparison("<", lambda x, y: compare(x, y) == LT(), tp)]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkOrd)  #48 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #58 (line in Coconut source)

def mkOrdLessEqual(le: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_A_3], bool], tp: TypeForm[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[Expr]:  #58 (line in Coconut source)
    """
    mkOrdLessEqual :: Typeable a => (a -> a -> Bool) -> [Expr]
    -- an order, which may be partial, from <=
    """  #62 (line in Coconut source)
    return [_comparison("<=", le, tp), _comparison("<", lambda x, y: not le(y, x), tp)]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkOrdLessEqual)  #58 (line in Coconut source)


def mkNameWith(name_: str, tp: T.Any) -> _coconut.typing.Sequence[Expr]:  #66 (line in Coconut source)
    """
    mkNameWith :: Typeable a => String -> a -> [Expr]
    -- what variables of a type are called
    """  #70 (line in Coconut source)
    return [Value("name", (mkFunTy)(asTypeRep(tp), typeRep(str)), const(name_)),]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNameWith)  #66 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def reifyEq(tp: TypeForm[_coconut_typevar_A_4]) -> _coconut.typing.Sequence[Expr]:  #74 (line in Coconut source)
    """
    reifyEq :: (Typeable a, Eq a) => a -> [Expr]
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(mkEq)((_coconut.operator.eq), tp)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyEq)  #74 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #81 (line in Coconut source)

def reifyOrd(tp: TypeForm[_coconut_typevar_A_5]) -> _coconut.typing.Sequence[Expr]:  #81 (line in Coconut source)
    """
    reifyOrd :: (Typeable a, Ord a) => a -> [Expr]
    """  #84 (line in Coconut source)
    return [  #85 (line in Coconut source)
        _comparison("<=", T.cast(T.Any, (_coconut.operator.le)), tp),  #86 (line in Coconut source)
        _comparison("<", T.cast(T.Any, (_coconut.operator.lt)), tp)]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyOrd)  #81 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #91 (line in Coconut source)

def reifyEqOrd(tp: TypeForm[_coconut_typevar_A_6]) -> _coconut.typing.Sequence[Expr]:  #91 (line in Coconut source)
    """
    reifyEqOrd :: (Typeable a, Ord a) => a -> [Expr]
    """  #94 (line in Coconut source)
    return [*reifyEq(tp), *reifyOrd(tp)]  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyEqOrd)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def reifyName(tp: T.Any) -> _coconut.typing.Sequence[Expr]:  #98 (line in Coconut source)
    """
    reifyName :: (Typeable a, Name a) => a -> [Expr]
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(mkNameWith)(name(tp), tp)  #102 (line in Coconut source)


# Finding them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyName)  #98 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def lookupComparison(op: str, t: TypeRep, instances: Instances) -> Maybe[Expr]:  #108 (line in Coconut source)
    """
    lookupComparison :: String -> TypeRep -> [Expr] -> Maybe Expr
    -- == or <= or < for a type, if it has it
    """  #112 (line in Coconut source)
    _coconut_where_found_0 = [  #122 (line in Coconut source)
        e for e in instances  #123 (line in Coconut source)
        if e.head.name == op and e.tp == mkComparisonTy(t)]  #124 (line in Coconut source)


    if _coconut_where_found_0:  #114 (line in Coconut source)
        return _coconut_tail_call_of(Just)(next(iter(_coconut_where_found_0)))  #114 (line in Coconut source)
    if not (_can_equal(t) if op in ("==", "/=") else _can_order(t)):  #116 (line in Coconut source)
        return nothing  #115 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #118 (line in Coconut source)
            Value(op, mkComparisonTy(t), _COMPARISONS[op], 2))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupComparison)  #108 (line in Coconut source)


_COMPARISONS: T.Mapping[str, _coconut.typing.Callable[[T.Any, T.Any], bool]] = {  #128 (line in Coconut source)
    "==": (_coconut.operator.eq),  #129 (line in Coconut source)
    "/=": (_coconut.operator.ne),  #130 (line in Coconut source)
    "<=": (_coconut.operator.le),  #131 (line in Coconut source)
    "<": (_coconut.operator.lt)}  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


def _can_equal(t: TypeRep) -> bool:  #136 (line in Coconut source)
    return (not isFunTy(t) and t.tycon is not T.Any and all(map(_can_equal, t.args)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_equal)  #136 (line in Coconut source)


def _can_order(t: TypeRep) -> bool:  #141 (line in Coconut source)
    """Whether <= works for a type's values, each with any other."""  #142 (line in Coconut source)
    return ((_coconut.isinstance)(  #143 (line in Coconut source)
        t.tycon, type)  #144 (line in Coconut source)
        and not isFunTy(t)  #145 (line in Coconut source)
        # (these have __lt__ only to say that they can't)
        and not (_coconut.issubclass)(t.tycon, (complex, dict))  #147 (line in Coconut source)
        and _defines_order(t.tycon)  #148 (line in Coconut source)
        and all(map(_can_order, t.args)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_order)  #141 (line in Coconut source)


def _defines_order(tp: type) -> bool:  #153 (line in Coconut source)
    """Whether a class says how it's ordered, which a data type only does if it's asked to."""  #154 (line in Coconut source)
    return any(  #155 (line in Coconut source)
        ("__lt__" in vars(cls)  #156 (line in Coconut source)
        for cls in tp.__mro__  #157 (line in Coconut source)
        if cls is not object and (cls is not tuple or tp is tuple)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defines_order)  #153 (line in Coconut source)


def isEqT(instances: Instances, t: TypeRep) -> bool:  #162 (line in Coconut source)
    """
    isEqT :: [Expr] -> TypeRep -> Bool
    """  #165 (line in Coconut source)
    return (isinstance)(lookupComparison("==", t, instances), Just)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEqT)  #162 (line in Coconut source)


def isOrdT(instances: Instances, t: TypeRep) -> bool:  #169 (line in Coconut source)
    """
    isOrdT :: [Expr] -> TypeRep -> Bool
    """  #172 (line in Coconut source)
    return (isinstance)(lookupComparison("<=", t, instances), Just)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOrdT)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def isEqOrdT(instances: Instances, t: TypeRep) -> bool:  #176 (line in Coconut source)
    if TYPE_CHECKING:  #176 (line in Coconut source)
        return (isEqT(instances, t) and isOrdT(instances, t))  #177 (line in Coconut source)
    else:  #177 (line in Coconut source)
        _coconut_tail_operand_0 = isEqT(instances, t)  #177 (line in Coconut source)
        if not _coconut_tail_operand_0:  #177 (line in Coconut source)
            return _coconut_tail_operand_0  #177 (line in Coconut source)
        return _coconut_tail_call_of(isOrdT)(instances, t)  #177 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEqOrdT)  #176 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def isEq(instances: Instances, e: Expr) -> bool:  #181 (line in Coconut source)
    return _coconut_tail_call_of(isEqT)(instances, typ(e))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEq)  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def isOrd(instances: Instances, e: Expr) -> bool:  #184 (line in Coconut source)
    return _coconut_tail_call_of(isOrdT)(instances, typ(e))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOrd)  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def isEqOrd(instances: Instances, e: Expr) -> bool:  #187 (line in Coconut source)
    return _coconut_tail_call_of(isEqOrdT)(instances, typ(e))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEqOrd)  #187 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def mkComparison(op: str, instances: Instances, x: Expr, y: Expr) -> Expr:  #190 (line in Coconut source)
    """
    mkComparison :: String -> [Expr] -> Expr -> Expr -> Expr
    -- compares two expressions, or is False if they can't be
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_compared)(lookupComparison(op, typ(x), instances), x, y)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkComparison)  #190 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _compared(found: Maybe[Expr], x: Expr, y: Expr) -> Expr:  #198 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #200 (line in Coconut source)
            compare = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #200 (line in Coconut source)
            if x.tp == y.tp:  #200 (line in Coconut source)
                return compare(x, y)  #200 (line in Coconut source)
        return val(False)  #201 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('1 found, x, y', {"found": 'Maybe[Expr]', "x": 'Expr', "y": 'Expr', "return": 'Expr'})  #198 (line in Coconut source)
    def _compared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #200 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #200 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #200 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2  #200 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_compare = _coconut_match_temp_3[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_0 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #200 (line in Coconut source)
                        _coconut_match_check_0 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                compare = _coconut_match_set_name_compare  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)
                y = _coconut_match_set_name_y  #200 (line in Coconut source)
                if x.tp == y.tp:  #200 (line in Coconut source)

                    return _coconut_tail_call_of(compare)(x, y)  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_0 = False  #200 (line in Coconut source)

        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 3:  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)

                return _coconut_tail_call_of(val)(False)  #201 (line in Coconut source)



        if not _coconut_match_check_0:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compared', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #198 (line in Coconut source)




@_coconut_tco  #204 (line in Coconut source)
def mkEquation(instances: Instances, x: Expr, y: Expr) -> Expr:  #204 (line in Coconut source)
    """
    mkEquation :: [Expr] -> Expr -> Expr -> Expr
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(mkComparison)("==", instances, x, y)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkEquation)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def mkComparisonLE(instances: Instances, x: Expr, y: Expr) -> Expr:  #211 (line in Coconut source)
    """
    mkComparisonLE :: [Expr] -> Expr -> Expr -> Expr
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(mkComparison)("<=", instances, x, y)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkComparisonLE)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def mkComparisonLT(instances: Instances, x: Expr, y: Expr) -> Expr:  #218 (line in Coconut source)
    """
    mkComparisonLT :: [Expr] -> Expr -> Expr -> Expr
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(mkComparison)("<", instances, x, y)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkComparisonLT)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def lookupName(instances: Instances, e: Expr) -> str:  #225 (line in Coconut source)
    """
    lookupName :: [Expr] -> Expr -> String
    -- what a variable of an expression's type is called first
    """  #229 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((  #230 (line in Coconut source)
            i.head.value(None)  #232 (line in Coconut source)
            for i in instances  #233 (line in Coconut source)
            if i.head.name == "name" and i.tp is not None and i.tp.args[0] == e.tp),  #234 (line in Coconut source)
        None)) is None:  #236 (line in Coconut source)
        return _coconut_tail_call_of(name)(typ(e))  #237 (line in Coconut source)
    return __coconut_none_coalesce_0__  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupName)  #225 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def lookupNames(instances: Instances, e: Expr) -> _coconut.typing.Iterable[str]:  #240 (line in Coconut source)
    """
    lookupNames :: [Expr] -> Expr -> [String]
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(variableNamesFromTemplate)(lookupName(instances, e))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupNames)  #240 (line in Coconut source)


def listVarsWith(instances: Instances, e: Expr) -> _coconut.typing.Iterable[Expr]:  #247 (line in Coconut source)
    """
    listVarsWith :: [Expr] -> Expr -> [Expr]
    """  #250 (line in Coconut source)
    return (map)(_coconut_complex_partial(varAsTypeOf, {1: e}, 2, ()), lookupNames(instances, e))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listVarsWith)  #247 (line in Coconut source)


def validApps(functions: _coconut.typing.Iterable[Expr], e: Expr) -> _coconut.typing.Sequence[Expr]:  #254 (line in Coconut source)
    """
    validApps :: [Expr] -> Expr -> [Expr]
    -- the functions that take such an argument, applied to it
    """  #258 (line in Coconut source)
    return [app for app in (func(e) for func in functions) if app.tp is not None]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validApps)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def findValidApp(functions: _coconut.typing.Iterable[Expr], e: Expr) -> Maybe[Expr]:  #262 (line in Coconut source)
    """
    findValidApp :: [Expr] -> Expr -> Maybe Expr
    """  #265 (line in Coconut source)
    _coconut_where_apps_0 = validApps(functions, e)  #267 (line in Coconut source)


    if _coconut_where_apps_0:  #266 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_apps_0[0])  #266 (line in Coconut source)
    return nothing  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findValidApp)  #262 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "findValidApp",  #271 (line in Coconut source)
    "Instances",  #272 (line in Coconut source)
    "isEq",  #273 (line in Coconut source)
    "isEqOrd",  #274 (line in Coconut source)
    "isEqOrdT",  #275 (line in Coconut source)
    "isEqT",  #276 (line in Coconut source)
    "isOrd",  #277 (line in Coconut source)
    "isOrdT",  #278 (line in Coconut source)
    "listVarsWith",  #279 (line in Coconut source)
    "lookupComparison",  #280 (line in Coconut source)
    "lookupName",  #281 (line in Coconut source)
    "lookupNames",  #282 (line in Coconut source)
    "mkComparison",  #283 (line in Coconut source)
    "mkComparisonLE",  #284 (line in Coconut source)
    "mkComparisonLT",  #285 (line in Coconut source)
    "mkEq",  #286 (line in Coconut source)
    "mkEquation",  #287 (line in Coconut source)
    "mkNameWith",  #288 (line in Coconut source)
    "mkOrd",  #289 (line in Coconut source)
    "mkOrdLessEqual",  #290 (line in Coconut source)
    "reifyEq",  #291 (line in Coconut source)
    "reifyEqOrd",  #292 (line in Coconut source)
    "reifyName",  #293 (line in Coconut source)
    "reifyOrd",  #294 (line in Coconut source)
    "validApps"]  #295 (line in Coconut source)
