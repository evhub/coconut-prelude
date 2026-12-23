#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x553dbc08

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #33 (line in Coconut source)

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

@_coconut_tco  #75 (line in Coconut source)
def descend(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_A_1], x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #75 (line in Coconut source)
    """
    descend :: Uniplate on => (on -> on) -> on -> on
    -- func applied to each of a value's children, but not further inside
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(over)(plate, func, x)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descend)  #75 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def descendM(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: _coconut_typevar_A_2) -> T.Any:  #83 (line in Coconut source)
    """
    descendM :: (Applicative m, Uniplate on) => (on -> m on) -> on -> m on
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(plate, func, x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendM)  #83 (line in Coconut source)


def _pairs(stores: _coconut.typing.Sequence[Store[T.Any, T.Any]]) -> T.List[T.Any]:  #90 (line in Coconut source)
    return [(s.position, s.accessor) for s in stores]  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #90 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def contexts(x: _coconut_typevar_A_3) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]])]:  #93 (line in Coconut source)
    """
    contexts :: Uniplate on => on -> [(on, on -> on)]
    -- everything that universe gives, each with a function that rebuilds the
    --  whole value with something else in its place
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(contextsOf(plate, x))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contexts)  #93 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def holes(x: _coconut_typevar_A_4) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_A_4]])]:  #102 (line in Coconut source)
    """
    holes :: Uniplate on => on -> [(on, on -> on)]
    -- contexts, but only for the children
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(holesOf(plate, x))  #107 (line in Coconut source)


# One type inside another:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #102 (line in Coconut source)


def _outermost(tp: T.Any) -> Traversal:  #113 (line in Coconut source)
    """The outermost values of a type in a value, which might be the value itself."""  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _coconut_where__go_0(k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #115 (line in Coconut source)
        if _is_a(tp, x):  #116 (line in Coconut source)
            return _coconut_tail_call_of(k)(x)  #116 (line in Coconut source)
        return _coconut_tail_call_of(_inside)(tp, k, x)  #116 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__go_0, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #116 (line in Coconut source)


    return _coconut_partial(plain, _coconut_where__go_0)  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outermost)  #113 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    def _plate_in(tp: T.Any) -> Traversal:  #119 (line in Coconut source)
        """The children of values that have been found by their type (see the module's docstring about str)."""  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'Traversal'})  #119 (line in Coconut source)
    def _plate_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """The children of values that have been found by their type (see the module's docstring about str)."""  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #119 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #122 (line in Coconut source)
                tp = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #122 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #122 (line in Coconut source)
                if tp in (str, bytes):  #122 (line in Coconut source)

                    return ignored  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)

                return plate  #123 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plate_in:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




def biplate(tp: T.Any, x: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #126 (line in Coconut source)
    """
    biplate :: Biplate from to => from -> (Str to, Str to -> from)
    -- the outermost values of a type in x, which might be x itself, and a
    --  function that puts others in their place
    """  #131 (line in Coconut source)
    return (childrenBi(tp, x), lambda xs: refill(_outermost(tp), x, xs))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biplate)  #126 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def descendBi(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #135 (line in Coconut source)
    """
    descendBi :: Biplate from to => (to -> to) -> from -> from
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(over)(_outermost(tp), func, x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendBi)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def descendBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    descendBiM :: (Applicative m, Biplate from to) => (to -> m to) -> from -> m from
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(_outermost(tp), func, x)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(descendBiM)  #142 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def childrenBi(tp: TypeForm[_coconut_typevar_A_5], x: T.Any) -> T.List[_coconut_typevar_A_5]:  #149 (line in Coconut source)
    """
    childrenBi :: Biplate from to => from -> [to]
    -- the outermost values of a type in x
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(_outermost(tp), x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(childrenBi)  #149 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def universeBi(tp: TypeForm[_coconut_typevar_A_6], x: T.Any) -> T.List[_coconut_typevar_A_6]:  #157 (line in Coconut source)
    """
    universeBi :: Biplate from to => from -> [to]
    -- every value of a type in x, from the top down
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(universeOnOf)(_outermost(tp), _plate_in(tp), x)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeBi)  #157 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def transformBi(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: _coconut_typevar_S_1) -> _coconut_typevar_S_1:  #165 (line in Coconut source)
    """
    transformBi :: Biplate from to => (to -> to) -> from -> from
    -- func applied to every value of a type in x, from the bottom up
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(transformOnOf)(_outermost(tp), _plate_in(tp), func, x)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBi)  #165 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def transformBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #173 (line in Coconut source)
    """
    transformBiM :: (Monad m, Applicative m, Biplate from to) => (to -> m to) -> from -> m from
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(transformMOnOf)(_outermost(tp), _plate_in(tp), func, x)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBiM)  #173 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def rewriteBi(tp: T.Any, func: _coconut.typing.Callable[..., Maybe[T.Any]], x: _coconut_typevar_S_2) -> _coconut_typevar_S_2:  #180 (line in Coconut source)
    """
    rewriteBi :: Biplate from to => (to -> Maybe to) -> from -> from
    -- applies func everywhere until it gives Nothing everywhere
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(rewriteOnOf)(_outermost(tp), _plate_in(tp), func, x)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteBi)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def rewriteBiM(tp: T.Any, func: _coconut.typing.Callable[..., T.Any], x: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    rewriteBiM :: (Monad m, Applicative m, Biplate from to) => (to -> m (Maybe to)) -> from -> m from
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(rewriteMOnOf)(_outermost(tp), _plate_in(tp), func, x)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteBiM)  #188 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def contextsBi(tp: T.Any, x: _coconut_typevar_S_3) -> T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_S_3]])]:  #195 (line in Coconut source)
    """
    contextsBi :: Biplate from to => from -> [(to, to -> from)]
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(contextsOnOf(_outermost(tp), _plate_in(tp), x))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsBi)  #195 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def holesBi(tp: T.Any, x: _coconut_typevar_S_4) -> T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], _coconut_typevar_S_4]])]:  #202 (line in Coconut source)
    """
    holesBi :: Biplate from to => from -> [(to, to -> from)]
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of((_pairs))(holesOf(_outermost(tp), x))  #206 (line in Coconut source)


# Several types at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesBi)  #202 (line in Coconut source)


class Transformer(_coconut.typing.NamedTuple("Transformer", [("tp", 'T.Any'), ("func", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #212 (line in Coconut source)
    """
    data Transformer
    -- a type, and what to do to each value of it
    """  #216 (line in Coconut source)

    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('tp', 'func')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        tp: T.Any  #212 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, func,) = _coconut.data_field_getters(2)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)

    def __show__(self) -> str:  #218 (line in Coconut source)
        return "Transformer"  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'func'))  #218 (line in Coconut source)

def transformer(tp: T.Any, func: _coconut.typing.Callable[..., T.Any]) -> Transformer:  #221 (line in Coconut source)
    """
    transformer :: Data a => (a -> a) -> Transformer
    """  #224 (line in Coconut source)
    return Transformer(tp, func)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformer)  #221 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #228 (line in Coconut source)

def transformBis(groups: _coconut.typing.Sequence[_coconut.typing.Sequence[Transformer]], x: _coconut_typevar_S_5) -> _coconut_typevar_S_5:  #228 (line in Coconut source)
    """
    transformBis :: Data a => [[Transformer]] -> a -> a
    -- transformBi with each of these, the last one first:
    --  transformBis([[transformer(A, f), transformer(B, g)], [transformer(A, h)]], x)
    --  is transformBi(A, f, transformBi(B, g, transformBi(A, h, x)))
    """  #234 (line in Coconut source)
    return reduce(lambda y, t: transformBi(t.tp, t.func, y), ((list)((flatten)(groups)))[::-1], x)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformBis)  #228 (line in Coconut source)


__all__ = [  #238 (line in Coconut source)
    "children",  #239 (line in Coconut source)
    "para",  #240 (line in Coconut source)
    "rewrite",  #241 (line in Coconut source)
    "rewriteM",  #242 (line in Coconut source)
    "transform",  #243 (line in Coconut source)
    "transformM",  #244 (line in Coconut source)
    "universe",  #245 (line in Coconut source)
    "uniplate",  #246 (line in Coconut source)
    "descend",  #247 (line in Coconut source)
    "descendM",  #248 (line in Coconut source)
    "contexts",  #249 (line in Coconut source)
    "holes",  #250 (line in Coconut source)
    "biplate",  #251 (line in Coconut source)
    "descendBi",  #252 (line in Coconut source)
    "descendBiM",  #253 (line in Coconut source)
    "childrenBi",  #254 (line in Coconut source)
    "universeBi",  #255 (line in Coconut source)
    "transformBi",  #256 (line in Coconut source)
    "transformBiM",  #257 (line in Coconut source)
    "rewriteBi",  #258 (line in Coconut source)
    "rewriteBiM",  #259 (line in Coconut source)
    "contextsBi",  #260 (line in Coconut source)
    "holesBi",  #261 (line in Coconut source)
    "Transformer",  #262 (line in Coconut source)
    "transformer",  #263 (line in Coconut source)
    "transformBis"]  #264 (line in Coconut source)
