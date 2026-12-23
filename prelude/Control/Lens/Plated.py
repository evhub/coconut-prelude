#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x177f90a3

# Compiled with Coconut version 3.4.0-post_dev34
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
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from prelude.Data.Typeable import cast  #35 (line in Coconut source)
from prelude.util import _union_of  #36 (line in Coconut source)


class Plated(T.Protocol):  #39 (line in Coconut source)
    """
    class Plated a where
        plate :: Traversal' a a
    -- __plate__(k) is plate(k)(self)
    """  #44 (line in Coconut source)
    def __plate__(self, k: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #45 (line in Coconut source)
        ...  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    def _is_a(tp: T.Any, x: T.Any) -> bool:  #48 (line in Coconut source)
        """Whether a value has a type, where a Bool isn't an Int (unlike in Python)."""  #48 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'bool'})  #48 (line in Coconut source)
    def _is_a(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """Whether a value has a type, where a Bool isn't an Int (unlike in Python)."""  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #48 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                tp = _coconut_sentinel  #51 (line in Coconut source)
                x = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #51 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                if tp is int:  #51 (line in Coconut source)

                    return (isinstance)(x, int) and not (isinstance)(x, bool)  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #52 (line in Coconut source)
                tp = _coconut_sentinel  #52 (line in Coconut source)
                x = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, type):  #52 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #52 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                return (isinstance)(x, tp)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #53 (line in Coconut source)
                tp = _coconut_sentinel  #53 (line in Coconut source)
                x = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #53 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #53 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)

                return (isinstance)(cast(tp, x), Just)  #53 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_a:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




@_coconut_tco  #56 (line in Coconut source)
def _inside(cls: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #56 (line in Coconut source)
    """Applies k to the outermost values of a type inside x."""  #57 (line in Coconut source)
    _coconut_where_children_0 = list(_children(x))  #62 (line in Coconut source)


    if _coconut_where_children_0:  #59 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(_with_children, x), traverse(lambda child: (k if _is_a(cls, child) else _coconut_partial(_inside, cls, k))(child), _coconut_where_children_0))  #59 (line in Coconut source)
    return _coconut_tail_call_of(pure)(x)  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #56 (line in Coconut source)


def uniplate(cls: T.Any) -> Traversal:  #65 (line in Coconut source)
    """
    uniplate :: Data a => Traversal' a a
    -- the outermost values of a type inside another value
    """  #69 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_inside, cls))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniplate)  #65 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def _plate_of(k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #73 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 k, x', {"k": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #74 (line in Coconut source)
    def _plate_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #73 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                k = _coconut_sentinel  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #75 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                k = _coconut_match_set_name_k  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)
                if (defines)(x, "__plate__"):  #75 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plate__"))(k)  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_1 = False  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                k = _coconut_sentinel  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #76 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_8  #76 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, (list, str)):  #76 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_1 = True  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                k = _coconut_match_set_name_k  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)

                if x:  #76 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda xs: x[:1] + xs, k(x[1:]))  #76 (line in Coconut source)
                return _coconut_tail_call_of(pure)(x)  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                k = _coconut_sentinel  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #77 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_10  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                k = _coconut_match_set_name_k  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)

                return _coconut_tail_call_of(_inside)((type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__), k, x)  #77 (line in Coconut source)


#: plate :: Plated a => Traversal' a a
#: -- the immediate children of a value that have the same type as it
#: --  (for a list, that's its tail)

        if _coconut_match_check_1 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plate_of:', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




plate: Traversal = _coconut_partial(plain, _plate_of)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def children(x: T.Any) -> T.List[T.Any]:  #86 (line in Coconut source)
    """
    children :: Plated a => a -> [a]
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(plate, x)  #90 (line in Coconut source)


# Everything inside, lazily:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(children)  #86 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _all_from(l: Fold, x: T.Any) -> T.Any:  #96 (line in Coconut source)
    return _coconut_tail_call_of(Both)(Focus(x), Lazily((_all_from(l, child) for child in foci(l, x))))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_from)  #96 (line in Coconut source)


def cosmosOf(l: Fold) -> Fold:  #100 (line in Coconut source)
    """
    cosmosOf :: Fold a a -> Fold a a
    -- a value, l's foci in it, their foci, and so on, from the top down
    """  #104 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, x: phantom(in_sequence(map(k, in_order(_all_from(l, x))))))  #105 (line in Coconut source)


#: cosmos :: Plated a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOf)  #100 (line in Coconut source)


cosmos: Fold = cosmosOf(plate)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


def cosmosOn(d: Fold) -> Fold:  #112 (line in Coconut source)
    """
    cosmosOn :: Plated a => Fold s a -> Fold s a
    """  #115 (line in Coconut source)
    return _coconut_forward_compose(cosmos, d)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOn)  #112 (line in Coconut source)


def cosmosOnOf(d: Fold, l: Fold) -> Fold:  #119 (line in Coconut source)
    """
    cosmosOnOf :: Fold s a -> Fold a a -> Fold s a
    """  #122 (line in Coconut source)
    return _coconut_forward_compose(cosmosOf(l), d)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOnOf)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def universeOf(l: Fold, x: T.Any) -> T.List[T.Any]:  #126 (line in Coconut source)
    """
    universeOf :: Fold a a -> a -> [a]
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(cosmosOf(l), x)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOf)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def universe(x: T.Any) -> T.List[T.Any]:  #133 (line in Coconut source)
    """
    universe :: Plated a => a -> [a]
    -- a value and everything of the same type inside it, from the top down
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(universeOf)(plate, x)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universe)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def universeOn(b: Fold, s: T.Any) -> T.List[T.Any]:  #141 (line in Coconut source)
    """
    universeOn :: Plated a => Fold s a -> s -> [a]
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(universeOnOf)(b, plate, s)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOn)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def universeOnOf(b: Fold, l: Fold, s: T.Any) -> T.List[T.Any]:  #148 (line in Coconut source)
    """
    universeOnOf :: Fold s a -> Fold a a -> s -> [a]
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(_coconut_forward_compose(cosmosOf(l), b), s)  #152 (line in Coconut source)


# Changing everything inside, from the bottom up. These recurse in the State
#  monad (without using its state), which doesn't use Python's stack, so they
#  work on a structure of any depth.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOnOf)  #148 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _later(action: _coconut.typing.Callable[[], T.Any]) -> State[T.Any, T.Any]:  #160 (line in Coconut source)
    return _coconut_tail_call_of((bind))(State(lambda s: ((), s)), (lambda _: action()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #160 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _deeply(go: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #164 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(go(x), ())  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeply)  #164 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def transformOf(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #168 (line in Coconut source)
    """
    transformOf :: Traversal a b a b -> (b -> b) -> a -> b
    """  #171 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _coconut_where_go_0(y: T.Any) -> T.Any:  #172 (line in Coconut source)
        return _coconut_tail_call_of(_later)(lambda: (fmap)(func, applied(l, _coconut_where_go_0, y)))  #173 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #173 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_0, x)  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOf)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def transform(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    transform :: Plated a => (a -> a) -> a -> a
    -- applies func to everything of the same type inside a value, from the
    --  bottom up
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(transformOf)(plate, func, x)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def transformOn(b: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #185 (line in Coconut source)
    """
    transformOn :: Plated a => Setter s t a a -> (a -> a) -> s -> t
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transform, func), s)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOn)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def transformOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #192 (line in Coconut source)
    """
    transformOnOf :: Setter s t a b -> Traversal a b a b -> (b -> b) -> s -> t
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transformOf, l, func), s)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOnOf)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def rewriteOf(l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    rewriteOf :: Traversal a b a b -> (b -> Maybe a) -> a -> b
    """  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _coconut_where_go_1(y: T.Any) -> T.Any:  #203 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_later(lambda: applied(l, _coconut_where_go_1, y)), _coconut_where_again_0)  #204 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"T": lambda: T})  #204 (line in Coconut source)


    @_coconut_tco  #206 (line in Coconut source)
    def _coconut_where_again_0(y: T.Any) -> T.Any:  #206 (line in Coconut source)
        _coconut_where_m_0 = func(y)  #207 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #206 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_go_1)(_coconut_where_m_0.x)  #206 (line in Coconut source)
        return _coconut_tail_call_of(pure)(y)  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_again_0, None, lambda: {"T": lambda: T})  #206 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_1, x)  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOf)  #199 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def rewrite(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #210 (line in Coconut source)
    """
    rewrite :: Plated a => (a -> Maybe a) -> a -> a
    -- applies func everywhere until it gives Nothing everywhere
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(rewriteOf)(plate, func, x)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewrite)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def rewriteOn(b: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    rewriteOn :: Plated a => Setter s t a a -> (a -> Maybe a) -> s -> t
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewrite, func), s)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOn)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def rewriteOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #225 (line in Coconut source)
    """
    rewriteOnOf :: Setter s t a b -> Traversal a b a b -> (b -> Maybe a) -> s -> t
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewriteOf, l, func), s)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOnOf)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def paraOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #232 (line in Coconut source)
    """
    paraOf :: Fold a a -> (a -> [r] -> r) -> a -> r
    """  #235 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _coconut_where_go_2(y: T.Any) -> T.Any:  #236 (line in Coconut source)
        return _coconut_tail_call_of(_later)(lambda: (fmap)(_coconut_partial(func, y), traverse(_coconut_where_go_2, toListOf(l, y))))  #237 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_2, None, lambda: {"T": lambda: T})  #237 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_2, x)  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(paraOf)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def para(func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #240 (line in Coconut source)
    """
    para :: Plated a => (a -> [r] -> r) -> a -> r
    -- folds a value, where func gets each part and its children's results
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(paraOf)(plate, func, x)  #245 (line in Coconut source)


# With effects (in any monad):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #240 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def transformMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #251 (line in Coconut source)
    """
    transformMOf :: Monad m => Traversal a b a b -> (b -> m b) -> a -> m b
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverseOf(l, _coconut_partial(transformMOf, l, func), x), func)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOf)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def transformM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #258 (line in Coconut source)
    """
    transformM :: (Monad m, Plated a) => (a -> m a) -> a -> m a
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(plate, func, x)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformM)  #258 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def transformMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #265 (line in Coconut source)
    """
    transformMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m a) -> s -> m t
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformM, func), s)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOn)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def transformMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    transformMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m b) -> s -> m t
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformMOf, l, func), s)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOnOf)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def rewriteMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    rewriteMOf :: Monad m => Traversal a b a b -> (b -> m (Maybe a)) -> a -> m b
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(l, lambda y: (bind)(func(y), (lambda m: rewriteMOf(l, func, m.x) if (isinstance)(m, Just) else pure(y))), x)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOf)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def rewriteM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #286 (line in Coconut source)
    """
    rewriteM :: (Monad m, Plated a) => (a -> m (Maybe a)) -> a -> m a
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(rewriteMOf)(plate, func, x)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteM)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def rewriteMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    rewriteMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m (Maybe a)) -> s -> m t
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteM, func), s)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOn)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def rewriteMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #300 (line in Coconut source)
    """
    rewriteMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m (Maybe a)) -> s -> m t
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteMOf, l, func), s)  #304 (line in Coconut source)


# One part at a time:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOnOf)  #300 (line in Coconut source)


def contextsOf(l: Traversal, x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #310 (line in Coconut source)
    """
    contextsOf :: Traversal' a a -> a -> [Store a a]
    """  #313 (line in Coconut source)
    return [Store(ident, x),] + [  #314 (line in Coconut source)
        (fmap)(hole.accessor, inner) for hole in holesOf(l, x) for inner in contextsOf(l, hole.position)]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOf)  #310 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def contexts(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #319 (line in Coconut source)
    """
    contexts :: Plated a => a -> [Store a a]
    -- for each part that universe gives, a Store of it that rebuilds the
    --  whole value with just that part changed: peek(new, store)
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(contextsOf)(plate, x)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contexts)  #319 (line in Coconut source)


def contextsOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #328 (line in Coconut source)
    """
    contextsOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #331 (line in Coconut source)
    return [(fmap)(hole.accessor, inner) for hole in holesOf(b, s) for inner in contextsOf(l, hole.position)]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOnOf)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def contextsOn(b: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #335 (line in Coconut source)
    """
    contextsOn :: Plated a => Traversal s t a a -> s -> [Store a t]
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(contextsOnOf)(b, plate, s)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOn)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def holes(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #342 (line in Coconut source)
    """
    holes :: Plated a => a -> [Store a a]
    -- contexts, but only for the immediate children
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(plate, x)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #342 (line in Coconut source)


holesOn = holesOf  #350 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def holesOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #353 (line in Coconut source)
    """
    holesOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(_coconut_forward_compose(l, b), s)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOnOf)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def parts(k: T.Any) -> T.Any:  #360 (line in Coconut source)
    """
    parts :: Plated a => Lens' a [a]
    -- the immediate children, as one list
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(partsOf(plate))(k)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def deep(l: Traversal) -> Traversal:  #368 (line in Coconut source)
    """
    deep :: Plated s => Traversal s s a b -> Traversal s s a b
    -- l in the outermost parts that it has any foci in
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(deepOf)(plate, l)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deep)  #368 (line in Coconut source)


def composOpFold(unit: T.Any, op: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #376 (line in Coconut source)
    """
    composOpFold :: Plated a => b -> (b -> b -> b) -> (a -> b) -> a -> b
    """  #379 (line in Coconut source)
    return reduce(lambda acc, child: op(func(child), acc), children(x)[::-1], unit)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composOpFold)  #376 (line in Coconut source)


__all__ = [  #383 (line in Coconut source)
    "Plated",  #384 (line in Coconut source)
    "plate",  #385 (line in Coconut source)
    "uniplate",  #386 (line in Coconut source)
    "children",  #387 (line in Coconut source)
    "cosmosOf",  #388 (line in Coconut source)
    "cosmos",  #389 (line in Coconut source)
    "cosmosOn",  #390 (line in Coconut source)
    "cosmosOnOf",  #391 (line in Coconut source)
    "universeOf",  #392 (line in Coconut source)
    "universe",  #393 (line in Coconut source)
    "universeOn",  #394 (line in Coconut source)
    "universeOnOf",  #395 (line in Coconut source)
    "transformOf",  #396 (line in Coconut source)
    "transform",  #397 (line in Coconut source)
    "transformOn",  #398 (line in Coconut source)
    "transformOnOf",  #399 (line in Coconut source)
    "rewriteOf",  #400 (line in Coconut source)
    "rewrite",  #401 (line in Coconut source)
    "rewriteOn",  #402 (line in Coconut source)
    "rewriteOnOf",  #403 (line in Coconut source)
    "paraOf",  #404 (line in Coconut source)
    "para",  #405 (line in Coconut source)
    "transformMOf",  #406 (line in Coconut source)
    "transformM",  #407 (line in Coconut source)
    "transformMOn",  #408 (line in Coconut source)
    "transformMOnOf",  #409 (line in Coconut source)
    "rewriteMOf",  #410 (line in Coconut source)
    "rewriteM",  #411 (line in Coconut source)
    "rewriteMOn",  #412 (line in Coconut source)
    "rewriteMOnOf",  #413 (line in Coconut source)
    "contextsOf",  #414 (line in Coconut source)
    "contexts",  #415 (line in Coconut source)
    "contextsOnOf",  #416 (line in Coconut source)
    "contextsOn",  #417 (line in Coconut source)
    "holes",  #418 (line in Coconut source)
    "holesOn",  #419 (line in Coconut source)
    "holesOnOf",  #420 (line in Coconut source)
    "parts",  #421 (line in Coconut source)
    "deep",  #422 (line in Coconut source)
    "composOpFold"]  #423 (line in Coconut source)
