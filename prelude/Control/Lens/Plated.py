#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb795ae98

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../../prelude-source/Control/Lens/Plated.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Plated: the parts of a recursive type that have the same type
as the whole (Neil Mitchell's uniplate).

    union Expr:
        data Var(name: str)
        data Neg(expr: Expr)
        data Add(left: Expr, right: Expr)

    def simplify(e: Expr) -> Maybe[Expr]: ...  # Just a simpler e, or Nothing

    universe(Add(Var("x"), Neg(Var("y"))))     # every subexpression
    transform(func, expr)                      # func everywhere, bottom up
    rewrite(simplify, expr)                    # until nothing can be simplified

plate finds the parts of any union or data type by itself, including those
inside lists and other fields. A type can say what they are by defining
__plate__(self, k). The functions ending in Of take any traversal instead.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #21 (line in Coconut source)

from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.instances import defines  #25 (line in Coconut source)
from prelude.base.instances import method  #25 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #27 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #28 (line in Coconut source)
from prelude.Control.Lens.Internal import Both  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import Focus  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import Lazily  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import in_order  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import in_sequence  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import phantom  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #29 (line in Coconut source)
from prelude.Control.Lens.Internal import foci  #29 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #30 (line in Coconut source)
from prelude.Control.Lens.Traversal import traverseOf  #31 (line in Coconut source)
from prelude.Control.Lens.Traversal import holesOf  #31 (line in Coconut source)
from prelude.Control.Lens.Traversal import deepOf  #31 (line in Coconut source)
from prelude.Control.Lens.Traversal import partsOf  #31 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #32 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #32 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #32 (line in Coconut source)
from prelude.Control.Monad.State import State  #33 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #33 (line in Coconut source)
from prelude.Data.Data import _children  #34 (line in Coconut source)
from prelude.Data.Data import _with_children  #34 (line in Coconut source)
from prelude.util import _union_of  #35 (line in Coconut source)


class Plated(T.Protocol):  #38 (line in Coconut source)
    """
    class Plated a where
        plate :: Traversal' a a
    -- __plate__(k) is plate(k)(self)
    """  #43 (line in Coconut source)
    def __plate__(self, k: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #44 (line in Coconut source)
        ...  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def _inside(cls: type, k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #47 (line in Coconut source)
    """Applies k to the outermost values of a type inside x."""  #48 (line in Coconut source)
    _coconut_where_children_0 = list(_children(x))  #53 (line in Coconut source)


    if _coconut_where_children_0:  #50 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(_with_children, x), traverse(lambda child: (k if (isinstance)(child, cls) else _coconut_partial(_inside, cls, k))(child), _coconut_where_children_0))  #50 (line in Coconut source)
    return _coconut_tail_call_of(pure)(x)  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #47 (line in Coconut source)


def uniplate(cls: T.Any) -> Traversal:  #56 (line in Coconut source)
    """
    uniplate :: Data a => Traversal' a a
    -- the outermost values of a type inside another value
    """  #60 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_inside, cls))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniplate)  #56 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _plate_of(k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #64 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 k, x', {"k": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #65 (line in Coconut source)
    def _plate_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #64 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                k = _coconut_sentinel  #66 (line in Coconut source)
                x = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                k = _coconut_match_set_name_k  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)
                if (defines)(x, "__plate__"):  #66 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plate__"))(k)  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_check_0 = False  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                k = _coconut_sentinel  #67 (line in Coconut source)
                x = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #67 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #67 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_2  #67 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (list, str)):  #67 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                k = _coconut_match_set_name_k  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                if x:  #67 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda xs: x[:1] + xs, k(x[1:]))  #67 (line in Coconut source)
                return _coconut_tail_call_of(pure)(x)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                k = _coconut_sentinel  #68 (line in Coconut source)
                x = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #68 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_4  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                k = _coconut_match_set_name_k  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return _coconut_tail_call_of(_inside)((type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__), k, x)  #68 (line in Coconut source)


#: plate :: Plated a => Traversal' a a
#: -- the immediate children of a value that have the same type as it
#: --  (for a list, that's its tail)

        if _coconut_match_check_0 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plate_of:', _coconut_match_args)  #64 (line in Coconut source)




plate: Traversal = _coconut_partial(plain, _plate_of)  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def children(x: T.Any) -> T.List[T.Any]:  #77 (line in Coconut source)
    """
    children :: Plated a => a -> [a]
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(plate, x)  #81 (line in Coconut source)


# Everything inside, lazily:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(children)  #77 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _all_from(l: Fold, x: T.Any) -> T.Any:  #87 (line in Coconut source)
    return _coconut_tail_call_of(Both)(Focus(x), Lazily((_all_from(l, child) for child in foci(l, x))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_from)  #87 (line in Coconut source)


def cosmosOf(l: Fold) -> Fold:  #91 (line in Coconut source)
    """
    cosmosOf :: Fold a a -> Fold a a
    -- a value, l's foci in it, their foci, and so on, from the top down
    """  #95 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, x: phantom(in_sequence(map(k, in_order(_all_from(l, x))))))  #96 (line in Coconut source)


#: cosmos :: Plated a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOf)  #91 (line in Coconut source)


cosmos: Fold = cosmosOf(plate)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


def cosmosOn(d: Fold) -> Fold:  #103 (line in Coconut source)
    """
    cosmosOn :: Plated a => Fold s a -> Fold s a
    """  #106 (line in Coconut source)
    return _coconut_forward_compose(cosmos, d)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOn)  #103 (line in Coconut source)


def cosmosOnOf(d: Fold, l: Fold) -> Fold:  #110 (line in Coconut source)
    """
    cosmosOnOf :: Fold s a -> Fold a a -> Fold s a
    """  #113 (line in Coconut source)
    return _coconut_forward_compose(cosmosOf(l), d)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOnOf)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def universeOf(l: Fold, x: T.Any) -> T.List[T.Any]:  #117 (line in Coconut source)
    """
    universeOf :: Fold a a -> a -> [a]
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(cosmosOf(l), x)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOf)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def universe(x: T.Any) -> T.List[T.Any]:  #124 (line in Coconut source)
    """
    universe :: Plated a => a -> [a]
    -- a value and everything of the same type inside it, from the top down
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(universeOf)(plate, x)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universe)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def universeOn(b: Fold, s: T.Any) -> T.List[T.Any]:  #132 (line in Coconut source)
    """
    universeOn :: Plated a => Fold s a -> s -> [a]
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(universeOnOf)(b, plate, s)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOn)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def universeOnOf(b: Fold, l: Fold, s: T.Any) -> T.List[T.Any]:  #139 (line in Coconut source)
    """
    universeOnOf :: Fold s a -> Fold a a -> s -> [a]
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(_coconut_forward_compose(cosmosOf(l), b), s)  #143 (line in Coconut source)


# Changing everything inside, from the bottom up. These recurse in the State
#  monad (without using its state), which doesn't use Python's stack, so they
#  work on a structure of any depth.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOnOf)  #139 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _later(action: _coconut.typing.Callable[[], T.Any]) -> State[T.Any, T.Any]:  #151 (line in Coconut source)
    return _coconut_tail_call_of((bind))(State(lambda s: ((), s)), (lambda _: action()))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #151 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _deeply(go: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #155 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(go(x), ())  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeply)  #155 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def transformOf(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #159 (line in Coconut source)
    """
    transformOf :: Traversal a b a b -> (b -> b) -> a -> b
    """  #162 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def _coconut_where_go_0(y: T.Any) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_later)(lambda: (fmap)(func, applied(l, _coconut_where_go_0, y)))  #164 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #164 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_0, x)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOf)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def transform(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #167 (line in Coconut source)
    """
    transform :: Plated a => (a -> a) -> a -> a
    -- applies func to everything of the same type inside a value, from the
    --  bottom up
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(transformOf)(plate, func, x)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform)  #167 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def transformOn(b: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    transformOn :: Plated a => Setter s t a a -> (a -> a) -> s -> t
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transform, func), s)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOn)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def transformOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #183 (line in Coconut source)
    """
    transformOnOf :: Setter s t a b -> Traversal a b a b -> (b -> b) -> s -> t
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transformOf, l, func), s)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOnOf)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def rewriteOf(l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    rewriteOf :: Traversal a b a b -> (b -> Maybe a) -> a -> b
    """  #193 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _coconut_where_go_1(y: T.Any) -> T.Any:  #194 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_later(lambda: applied(l, _coconut_where_go_1, y)), _coconut_where_again_0)  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"T": lambda: T})  #195 (line in Coconut source)


    @_coconut_tco  #197 (line in Coconut source)
    def _coconut_where_again_0(y: T.Any) -> T.Any:  #197 (line in Coconut source)
        _coconut_where_m_0 = func(y)  #198 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #197 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_go_1)(_coconut_where_m_0.x)  #197 (line in Coconut source)
        return _coconut_tail_call_of(pure)(y)  #197 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_again_0, None, lambda: {"T": lambda: T})  #197 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_1, x)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOf)  #190 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def rewrite(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    rewrite :: Plated a => (a -> Maybe a) -> a -> a
    -- applies func everywhere until it gives Nothing everywhere
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(rewriteOf)(plate, func, x)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewrite)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def rewriteOn(b: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #209 (line in Coconut source)
    """
    rewriteOn :: Plated a => Setter s t a a -> (a -> Maybe a) -> s -> t
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewrite, func), s)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOn)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def rewriteOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    rewriteOnOf :: Setter s t a b -> Traversal a b a b -> (b -> Maybe a) -> s -> t
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewriteOf, l, func), s)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOnOf)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def paraOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #223 (line in Coconut source)
    """
    paraOf :: Fold a a -> (a -> [r] -> r) -> a -> r
    """  #226 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _coconut_where_go_2(y: T.Any) -> T.Any:  #227 (line in Coconut source)
        return _coconut_tail_call_of(_later)(lambda: (fmap)(_coconut_partial(func, y), traverse(_coconut_where_go_2, toListOf(l, y))))  #228 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_2, None, lambda: {"T": lambda: T})  #228 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_2, x)  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(paraOf)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def para(func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #231 (line in Coconut source)
    """
    para :: Plated a => (a -> [r] -> r) -> a -> r
    -- folds a value, where func gets each part and its children's results
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(paraOf)(plate, func, x)  #236 (line in Coconut source)


# With effects (in any monad):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def transformMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #242 (line in Coconut source)
    """
    transformMOf :: Monad m => Traversal a b a b -> (b -> m b) -> a -> m b
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverseOf(l, _coconut_partial(transformMOf, l, func), x), func)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOf)  #242 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def transformM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #249 (line in Coconut source)
    """
    transformM :: (Monad m, Plated a) => (a -> m a) -> a -> m a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(plate, func, x)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformM)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def transformMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #256 (line in Coconut source)
    """
    transformMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m a) -> s -> m t
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformM, func), s)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOn)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def transformMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    transformMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m b) -> s -> m t
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformMOf, l, func), s)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOnOf)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def rewriteMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #270 (line in Coconut source)
    """
    rewriteMOf :: Monad m => Traversal a b a b -> (b -> m (Maybe a)) -> a -> m b
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(l, lambda y: (bind)(func(y), (lambda m: rewriteMOf(l, func, m.x) if (isinstance)(m, Just) else pure(y))), x)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOf)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def rewriteM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    rewriteM :: (Monad m, Plated a) => (a -> m (Maybe a)) -> a -> m a
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(rewriteMOf)(plate, func, x)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteM)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def rewriteMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #284 (line in Coconut source)
    """
    rewriteMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m (Maybe a)) -> s -> m t
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteM, func), s)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOn)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def rewriteMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #291 (line in Coconut source)
    """
    rewriteMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m (Maybe a)) -> s -> m t
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteMOf, l, func), s)  #295 (line in Coconut source)


# One part at a time:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOnOf)  #291 (line in Coconut source)


def contextsOf(l: Traversal, x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #301 (line in Coconut source)
    """
    contextsOf :: Traversal' a a -> a -> [Store a a]
    """  #304 (line in Coconut source)
    return [Store(ident, x),] + [  #305 (line in Coconut source)
        (fmap)(hole.accessor, inner) for hole in holesOf(l, x) for inner in contextsOf(l, hole.position)]  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOf)  #301 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def contexts(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #310 (line in Coconut source)
    """
    contexts :: Plated a => a -> [Store a a]
    -- for each part that universe gives, a Store of it that rebuilds the
    --  whole value with just that part changed: peek(new, store)
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(contextsOf)(plate, x)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contexts)  #310 (line in Coconut source)


def contextsOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #319 (line in Coconut source)
    """
    contextsOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #322 (line in Coconut source)
    return [(fmap)(hole.accessor, inner) for hole in holesOf(b, s) for inner in contextsOf(l, hole.position)]  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOnOf)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def contextsOn(b: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #326 (line in Coconut source)
    """
    contextsOn :: Plated a => Traversal s t a a -> s -> [Store a t]
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(contextsOnOf)(b, plate, s)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOn)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def holes(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #333 (line in Coconut source)
    """
    holes :: Plated a => a -> [Store a a]
    -- contexts, but only for the immediate children
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(plate, x)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #333 (line in Coconut source)


holesOn = holesOf  #341 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def holesOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #344 (line in Coconut source)
    """
    holesOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(_coconut_forward_compose(l, b), s)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOnOf)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def parts(k: T.Any) -> T.Any:  #351 (line in Coconut source)
    """
    parts :: Plated a => Lens' a [a]
    -- the immediate children, as one list
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of(partsOf(plate))(k)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts)  #351 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def deep(l: Traversal) -> Traversal:  #359 (line in Coconut source)
    """
    deep :: Plated s => Traversal s s a b -> Traversal s s a b
    -- l in the outermost parts that it has any foci in
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(deepOf)(plate, l)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deep)  #359 (line in Coconut source)


def composOpFold(unit: T.Any, op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #367 (line in Coconut source)
    """
    composOpFold :: Plated a => b -> (b -> b -> b) -> (a -> b) -> a -> b
    """  #370 (line in Coconut source)
    return reduce(lambda acc, child: op(func(child), acc), children(x)[::-1], unit)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composOpFold)  #367 (line in Coconut source)


__all__ = [  #374 (line in Coconut source)
    "Plated",  #375 (line in Coconut source)
    "plate",  #376 (line in Coconut source)
    "uniplate",  #377 (line in Coconut source)
    "children",  #378 (line in Coconut source)
    "cosmosOf",  #379 (line in Coconut source)
    "cosmos",  #380 (line in Coconut source)
    "cosmosOn",  #381 (line in Coconut source)
    "cosmosOnOf",  #382 (line in Coconut source)
    "universeOf",  #383 (line in Coconut source)
    "universe",  #384 (line in Coconut source)
    "universeOn",  #385 (line in Coconut source)
    "universeOnOf",  #386 (line in Coconut source)
    "transformOf",  #387 (line in Coconut source)
    "transform",  #388 (line in Coconut source)
    "transformOn",  #389 (line in Coconut source)
    "transformOnOf",  #390 (line in Coconut source)
    "rewriteOf",  #391 (line in Coconut source)
    "rewrite",  #392 (line in Coconut source)
    "rewriteOn",  #393 (line in Coconut source)
    "rewriteOnOf",  #394 (line in Coconut source)
    "paraOf",  #395 (line in Coconut source)
    "para",  #396 (line in Coconut source)
    "transformMOf",  #397 (line in Coconut source)
    "transformM",  #398 (line in Coconut source)
    "transformMOn",  #399 (line in Coconut source)
    "transformMOnOf",  #400 (line in Coconut source)
    "rewriteMOf",  #401 (line in Coconut source)
    "rewriteM",  #402 (line in Coconut source)
    "rewriteMOn",  #403 (line in Coconut source)
    "rewriteMOnOf",  #404 (line in Coconut source)
    "contextsOf",  #405 (line in Coconut source)
    "contexts",  #406 (line in Coconut source)
    "contextsOnOf",  #407 (line in Coconut source)
    "contextsOn",  #408 (line in Coconut source)
    "holes",  #409 (line in Coconut source)
    "holesOn",  #410 (line in Coconut source)
    "holesOnOf",  #411 (line in Coconut source)
    "parts",  #412 (line in Coconut source)
    "deep",  #413 (line in Coconut source)
    "composOpFold"]  #414 (line in Coconut source)
