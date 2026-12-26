#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fc308a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Generics/Uniplate/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Generics.Uniplate: simple generic traversals (Neil Mitchell's uniplate
package), for any data type or union, without writing anything for it.

    union Expr:
        data Val(x: int)
        data Var(name: str)
        data Neg(expr: Expr)
        data Add(left: Expr, right: Expr)

    universe(e)                            # every subexpression
    transform(simplify, e)                 # from the bottom up
    rewrite(simplify, e)                   # until simplify gives nothing

The functions ending in Bi work on every value of one type in something of
another. Haskell finds the type from the function's, and here it's given
first:

    data Stmt(name: str, exprs: Expr[])

    universeBi(Expr, stmts)                # every expression in the statements
    transformBi(Expr, simplify, stmts)
    childrenBi(str, e)                     # the names of the variables

The immediate children of a value are found by looking inside it, as with
Haskell's Data.Generics.Uniplate.Data, whose name for this module also
works. A type can say what they are instead by defining __plate__(self, k)
(see Control.Lens.Plated, which these functions are made from, and which has
versions of them that take any traversal). A list's child is its tail, but a
str that's found by a function ending in Bi has no children.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #36 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #37 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #38 (line in Coconut source)
from prelude.Control.Lens.Internal import refill  #38 (line in Coconut source)
from prelude.Control.Lens.Plated import _inside  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import _is_a  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import children  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import contextsOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import contextsOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import para  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import plate  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import rewrite  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import rewriteM  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import rewriteMOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import rewriteOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import transform  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import transformM  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import transformMOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import transformOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import universe  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Plated import universeOnOf  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #58 (line in Coconut source)
from prelude.Control.Lens.Traversal import holesOf  #59 (line in Coconut source)
from prelude.Control.Lens.Traversal import ignored  #59 (line in Coconut source)
from prelude.Control.Lens.Traversal import traverseOf  #59 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #60 (line in Coconut source)
from prelude.typevars import TypeForm  #61 (line in Coconut source)


# One type:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)

def uniplate(x: _coconut_typevar_A_0) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_0], _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_A_0]], _coconut_typevar_A_0]]):  #67 (line in Coconut source)
    """
    uniplate :: Uniplate on => on -> (Str on, Str on -> on)
    -- a value's children, and a function that puts others in their place
    """  #71 (line in Coconut source)
    return (children(x), lambda xs: refill(plate, x, xs))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniplate)  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def descend(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1], x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #75 (line in Coconut source)
    """
    descend :: Uniplate on => (on -> on) -> on -> on
    -- func applied to each of a value's children, but not further inside
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(over)(plate, func, x)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descend)  #75 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def descendM(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut_typevar_A_2) -> T.Any:  #83 (line in Coconut source)
    """
    descendM :: (Applicative m, Uniplate on) => (on -> m on) -> on -> m on
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(plate, func, x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendM)  #83 (line in Coconut source)


def _pairs(stores: _coconut.typing.Sequence[Store[T.Any, T.Any]]) -> T.List[T.Any]:  #90 (line in Coconut source)
    return [(s.position, s.accessor) for s in stores]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def contexts(x: _coconut_typevar_A_3) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]])]:  #95 (line in Coconut source)
    """
    contexts :: Uniplate on => on -> [(on, on -> on)]
    -- everything that universe gives, each with a function that rebuilds the
    --  whole value with something else in its place
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(contextsOf(plate, x))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contexts)  #95 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def holes(x: _coconut_typevar_A_4) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4]])]:  #104 (line in Coconut source)
    """
    holes :: Uniplate on => on -> [(on, on -> on)]
    -- contexts, but only for the children
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(holesOf(plate, x))  #109 (line in Coconut source)


# One type inside another:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #104 (line in Coconut source)


def _outermost(tp: T.Any) -> Traversal:  #115 (line in Coconut source)
    """The outermost values of a type in a value, which might be the value itself."""  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _coconut_where__go_0(k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #117 (line in Coconut source)
        if _is_a(tp, x):  #119 (line in Coconut source)
            return _coconut_tail_call_of(k)(x)  #119 (line in Coconut source)
        return _coconut_tail_call_of(_inside)(tp, k, x)  #119 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__go_0, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #118 (line in Coconut source)


    return _coconut_partial(plain, _coconut_where__go_0)  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outermost)  #115 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    def _plate_in(tp: T.Any) -> Traversal:  #123 (line in Coconut source)
        """The children of values that have been found by their type (see the module's docstring about str)."""  #123 (line in Coconut source)

        _coconut_case_tp_0 = tp  #126 (line in Coconut source)
        if _coconut_case_tp_0 in (str, bytes):  #126 (line in Coconut source)
            return ignored  #126 (line in Coconut source)
        return plate  #127 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'Traversal'})  #123 (line in Coconut source)
    def _plate_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """The children of values that have been found by their type (see the module's docstring about str)."""  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #126 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #126 (line in Coconut source)
                if tp in (str, bytes):  #126 (line in Coconut source)

                    return ignored  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_0 = False  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)

                return plate  #127 (line in Coconut source)



        if _coconut_match_check_0 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plate_in', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




def biplate(tp: T.Any, x: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #130 (line in Coconut source)
    """
    biplate :: Biplate from to => from -> (Str to, Str to -> from)
    -- the outermost values of a type in x, which might be x itself, and a
    --  function that puts others in their place
    """  #135 (line in Coconut source)
    return (childrenBi(tp, x), lambda xs: refill(_outermost(tp), x, xs))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biplate)  #130 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def descendBi(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #139 (line in Coconut source)
    """
    descendBi :: Biplate from to => (to -> to) -> from -> from
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(over)(_outermost(tp), func, x)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendBi)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def descendBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #146 (line in Coconut source)
    """
    descendBiM :: (Applicative m, Biplate from to) => (to -> m to) -> from -> m from
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(_outermost(tp), func, x)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendBiM)  #146 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def childrenBi(tp: TypeForm[_coconut_typevar_A_5], x: T.Any) -> T.List[_coconut_typevar_A_5]:  #153 (line in Coconut source)
    """
    childrenBi :: Biplate from to => from -> [to]
    -- the outermost values of a type in x
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(_outermost(tp), x)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(childrenBi)  #153 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def universeBi(tp: TypeForm[_coconut_typevar_A_6], x: T.Any) -> T.List[_coconut_typevar_A_6]:  #161 (line in Coconut source)
    """
    universeBi :: Biplate from to => from -> [to]
    -- every value of a type in x, from the top down
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(universeOnOf)(_outermost(tp), _plate_in(tp), x)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeBi)  #161 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def transformBi(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #169 (line in Coconut source)
    """
    transformBi :: Biplate from to => (to -> to) -> from -> from
    -- func applied to every value of a type in x, from the bottom up
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(transformOnOf)(_outermost(tp), _plate_in(tp), func, x)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBi)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def transformBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #177 (line in Coconut source)
    """
    transformBiM :: (Monad m, Applicative m, Biplate from to) => (to -> m to) -> from -> m from
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(transformMOnOf)(_outermost(tp), _plate_in(tp), func, x)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBiM)  #177 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def rewriteBi(tp: T.Any, func: _coconut.typing.Callable[..., Maybe[T.Any]], x: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #184 (line in Coconut source)
    """
    rewriteBi :: Biplate from to => (to -> Maybe to) -> from -> from
    -- applies func everywhere until it gives Nothing everywhere
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(rewriteOnOf)(_outermost(tp), _plate_in(tp), func, x)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteBi)  #184 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def rewriteBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    rewriteBiM :: (Monad m, Applicative m, Biplate from to) => (to -> m (Maybe to)) -> from -> m from
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(rewriteMOnOf)(_outermost(tp), _plate_in(tp), func, x)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteBiM)  #192 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def contextsBi(tp: T.Any, x: _coconut_typevar_S_3) -> T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_S_3]])]:  #199 (line in Coconut source)
    """
    contextsBi :: Biplate from to => from -> [(to, to -> from)]
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(contextsOnOf(_outermost(tp), _plate_in(tp), x))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsBi)  #199 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def holesBi(tp: T.Any, x: _coconut_typevar_S_4) -> T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_S_4]])]:  #206 (line in Coconut source)
    """
    holesBi :: Biplate from to => from -> [(to, to -> from)]
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(holesOf(_outermost(tp), x))  #210 (line in Coconut source)


# Several types at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesBi)  #206 (line in Coconut source)


class Transformer(_coconut.NamedTuple("Transformer", [("tp", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #216 (line in Coconut source)
    """
    data Transformer
    -- a type, and what to do to each value of it
    """  #220 (line in Coconut source)

    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('tp', 'func')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        tp: T.Any  #216 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, func,) = _coconut.data_field_getters(2)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)

    def __show__(self) -> str:  #222 (line in Coconut source)
        return "Transformer"  #222 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'func'))  #222 (line in Coconut source)

def transformer(tp: T.Any, func: _coconut.typing.Callable[..., T.Any]) -> Transformer:  #225 (line in Coconut source)
    """
    transformer :: Data a => (a -> a) -> Transformer
    """  #228 (line in Coconut source)
    return Transformer(tp, func)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformer)  #225 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #232 (line in Coconut source)

def transformBis(groups: _coconut.typing.Sequence[_coconut.typing.Sequence[Transformer]], x: _coconut_typevar_S_5) -> _coconut_typevar_S_5:  #232 (line in Coconut source)
    """
    transformBis :: Data a => [[Transformer]] -> a -> a
    -- transformBi with each of these, the last one first:
    --  transformBis([[transformer(A, f), transformer(B, g)], [transformer(A, h)]], x)
    --  is transformBi(A, f, transformBi(B, g, transformBi(A, h, x)))
    """  #238 (line in Coconut source)
    return reduce(lambda y, t: transformBi(t.tp, t.func, y), ((list)((flatten)(groups)))[::-1], x)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBis)  #232 (line in Coconut source)


__all__ = [  #242 (line in Coconut source)
    "children",  #243 (line in Coconut source)
    "para",  #244 (line in Coconut source)
    "rewrite",  #245 (line in Coconut source)
    "rewriteM",  #246 (line in Coconut source)
    "transform",  #247 (line in Coconut source)
    "transformM",  #248 (line in Coconut source)
    "universe",  #249 (line in Coconut source)
    "uniplate",  #250 (line in Coconut source)
    "descend",  #251 (line in Coconut source)
    "descendM",  #252 (line in Coconut source)
    "contexts",  #253 (line in Coconut source)
    "holes",  #254 (line in Coconut source)
    "biplate",  #255 (line in Coconut source)
    "descendBi",  #256 (line in Coconut source)
    "descendBiM",  #257 (line in Coconut source)
    "childrenBi",  #258 (line in Coconut source)
    "universeBi",  #259 (line in Coconut source)
    "transformBi",  #260 (line in Coconut source)
    "transformBiM",  #261 (line in Coconut source)
    "rewriteBi",  #262 (line in Coconut source)
    "rewriteBiM",  #263 (line in Coconut source)
    "contextsBi",  #264 (line in Coconut source)
    "holesBi",  #265 (line in Coconut source)
    "Transformer",  #266 (line in Coconut source)
    "transformer",  #267 (line in Coconut source)
    "transformBis"]  #268 (line in Coconut source)
