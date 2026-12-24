#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2388f77

# Compiled with Coconut version 3.4.0-post_dev39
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Control.Lens.Setter import over  #40 (line in Coconut source)
from prelude.Control.Lens.Traversal import traverseOf  #41 (line in Coconut source)
from prelude.Control.Lens.Traversal import holesOf  #41 (line in Coconut source)
from prelude.Control.Lens.Traversal import deepOf  #41 (line in Coconut source)
from prelude.Control.Lens.Traversal import partsOf  #41 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #42 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #42 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #42 (line in Coconut source)
from prelude.Control.Monad.State import State  #43 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #43 (line in Coconut source)
from prelude.Data.Data import _children  #44 (line in Coconut source)
from prelude.Data.Data import _with_children  #44 (line in Coconut source)
from prelude.Data.Typeable import cast  #45 (line in Coconut source)
from prelude.util import _union_of  #46 (line in Coconut source)


class Plated(T.Protocol):  #49 (line in Coconut source)
    """
    class Plated a where
        plate :: Traversal' a a
    -- __plate__(k) is plate(k)(self)
    """  #54 (line in Coconut source)
    def __plate__(self, k: _coconut.typing.Callable[[T.Any], T.Any], /) -> T.Any:  #55 (line in Coconut source)
        ...  #55 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #55 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    def _is_a(tp: T.Any, x: T.Any) -> bool:  #58 (line in Coconut source)
        """Whether a value has a type, where a Bool isn't an Int (unlike in Python)."""  #58 (line in Coconut source)

        _coconut_case_tp_0 = tp  #61 (line in Coconut source)
        _coconut_case_x_0 = x  #61 (line in Coconut source)
        if _coconut_case_tp_0 is int:  #61 (line in Coconut source)
            return (isinstance)(_coconut_case_x_0, int) and not (isinstance)(_coconut_case_x_0, bool)  #61 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #62 (line in Coconut source)
            _coconut_case_tp_1 = tp  #62 (line in Coconut source)
            return (isinstance)(x, _coconut_case_tp_1)  #62 (line in Coconut source)
        return (isinstance)(cast(tp, x), Just)  #63 (line in Coconut source)


else:  #58 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'bool'})  #58 (line in Coconut source)
    def _is_a(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """Whether a value has a type, where a Bool isn't an Int (unlike in Python)."""  #58 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #61 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                if tp is int:  #61 (line in Coconut source)

                    return (isinstance)(x, int) and not (isinstance)(x, bool)  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_0 = False  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #62 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #62 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, type):  #62 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_2  #62 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #62 (line in Coconut source)
                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                        _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)

                return (isinstance)(x, tp)  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #63 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #63 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return (isinstance)(cast(tp, x), Just)  #63 (line in Coconut source)



        if _coconut_match_check_0 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_a:', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




@_coconut_tco  #66 (line in Coconut source)
def _inside(cls: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #66 (line in Coconut source)
    """Applies k to the outermost values of a type inside x."""  #67 (line in Coconut source)
    _coconut_where_children_0 = list(_children(x))  #72 (line in Coconut source)


    if _coconut_where_children_0:  #69 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(_with_children, x), traverse(lambda child: (k if _is_a(cls, child) else _coconut_partial(_inside, cls, k))(child), _coconut_where_children_0))  #69 (line in Coconut source)
    return _coconut_tail_call_of(pure)(x)  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #66 (line in Coconut source)


def uniplate(cls: T.Any) -> Traversal:  #75 (line in Coconut source)
    """
    uniplate :: Data a => Traversal' a a
    -- the outermost values of a type inside another value
    """  #79 (line in Coconut source)
    return _coconut_partial(plain, _coconut_partial(_inside, cls))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniplate)  #75 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _plate_of(k: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #83 (line in Coconut source)

        _coconut_case_x_1 = x  #85 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__plate__"):  #85 (line in Coconut source)
            return method(_coconut_case_x_1, "__plate__")(k)  #85 (line in Coconut source)
        _coconut_case_item_0 = x  #86 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #86 (line in Coconut source)
            return ((fmap)(lambda xs: _coconut_case_x_2[:1] + xs, k(_coconut_case_x_2[1:])) if _coconut_case_x_2 else pure(_coconut_case_x_2))  #87 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #89 (line in Coconut source)
        return _inside((type(_coconut_case_x_3) if (__coconut_none_coalesce_0__ := _union_of(type(_coconut_case_x_3))) is None else __coconut_none_coalesce_0__), k, _coconut_case_x_3)  #89 (line in Coconut source)


#: plate :: Plated a => Traversal' a a
#: -- the immediate children of a value that have the same type as it
#: --  (for a list, that's its tail)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 k, x', {"k": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #84 (line in Coconut source)
    def _plate_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #85 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                k = _coconut_match_set_name_k  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                if (defines)(x, "__plate__"):  #85 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__plate__"))(k)  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #86 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_8  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, (list, str)):  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                k = _coconut_match_set_name_k  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                if x:  #87 (line in Coconut source)
                    return _coconut_tail_call_of((fmap))(lambda xs: x[:1] + xs, k(x[1:]))  #87 (line in Coconut source)
                return _coconut_tail_call_of(pure)(x)  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #89 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_10  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                k = _coconut_match_set_name_k  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)

                return _coconut_tail_call_of(_inside)((type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__), k, x)  #89 (line in Coconut source)






        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plate_of:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




plate: Traversal = _coconut_partial(plain, _plate_of)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def children(x: T.Any) -> T.List[T.Any]:  #98 (line in Coconut source)
    """
    children :: Plated a => a -> [a]
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(plate, x)  #102 (line in Coconut source)


# Everything inside, lazily:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(children)  #98 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _all_from(l: Fold, x: T.Any) -> T.Any:  #108 (line in Coconut source)
    return _coconut_tail_call_of(Both)(Focus(x), Lazily((_all_from(l, child) for child in foci(l, x))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_from)  #108 (line in Coconut source)


def cosmosOf(l: Fold) -> Fold:  #112 (line in Coconut source)
    """
    cosmosOf :: Fold a a -> Fold a a
    -- a value, l's foci in it, their foci, and so on, from the top down
    """  #116 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, x: phantom(in_sequence(map(k, in_order(_all_from(l, x))))))  #117 (line in Coconut source)


#: cosmos :: Plated a => Fold a a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOf)  #112 (line in Coconut source)


cosmos: Fold = cosmosOf(plate)  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


def cosmosOn(d: Fold) -> Fold:  #124 (line in Coconut source)
    """
    cosmosOn :: Plated a => Fold s a -> Fold s a
    """  #127 (line in Coconut source)
    return _coconut_forward_compose(cosmos, d)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOn)  #124 (line in Coconut source)


def cosmosOnOf(d: Fold, l: Fold) -> Fold:  #131 (line in Coconut source)
    """
    cosmosOnOf :: Fold s a -> Fold a a -> Fold s a
    """  #134 (line in Coconut source)
    return _coconut_forward_compose(cosmosOf(l), d)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cosmosOnOf)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def universeOf(l: Fold, x: T.Any) -> T.List[T.Any]:  #138 (line in Coconut source)
    """
    universeOf :: Fold a a -> a -> [a]
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(cosmosOf(l), x)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOf)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def universe(x: T.Any) -> T.List[T.Any]:  #145 (line in Coconut source)
    """
    universe :: Plated a => a -> [a]
    -- a value and everything of the same type inside it, from the top down
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(universeOf)(plate, x)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universe)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def universeOn(b: Fold, s: T.Any) -> T.List[T.Any]:  #153 (line in Coconut source)
    """
    universeOn :: Plated a => Fold s a -> s -> [a]
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(universeOnOf)(b, plate, s)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOn)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def universeOnOf(b: Fold, l: Fold, s: T.Any) -> T.List[T.Any]:  #160 (line in Coconut source)
    """
    universeOnOf :: Fold s a -> Fold a a -> s -> [a]
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(toListOf)(_coconut_forward_compose(cosmosOf(l), b), s)  #164 (line in Coconut source)


# Changing everything inside, from the bottom up. These recurse in the State
#  monad (without using its state), which doesn't use Python's stack, so they
#  work on a structure of any depth.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeOnOf)  #160 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _later(action: _coconut.typing.Callable[[], T.Any]) -> State[T.Any, T.Any]:  #172 (line in Coconut source)
    return _coconut_tail_call_of((bind))(State(lambda s: ((), s)), (lambda _: action()))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #172 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _deeply(go: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #176 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(go(x), ())  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeply)  #176 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def transformOf(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    transformOf :: Traversal a b a b -> (b -> b) -> a -> b
    """  #183 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _coconut_where_go_0(y: T.Any) -> T.Any:  #184 (line in Coconut source)
        return _coconut_tail_call_of(_later)(lambda: (fmap)(func, applied(l, _coconut_where_go_0, y)))  #185 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"T": lambda: T})  #185 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_0, x)  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOf)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def transform(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #188 (line in Coconut source)
    """
    transform :: Plated a => (a -> a) -> a -> a
    -- applies func to everything of the same type inside a value, from the
    --  bottom up
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(transformOf)(plate, func, x)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform)  #188 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def transformOn(b: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #197 (line in Coconut source)
    """
    transformOn :: Plated a => Setter s t a a -> (a -> a) -> s -> t
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transform, func), s)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOn)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def transformOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #204 (line in Coconut source)
    """
    transformOnOf :: Setter s t a b -> Traversal a b a b -> (b -> b) -> s -> t
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(transformOf, l, func), s)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformOnOf)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def rewriteOf(l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    rewriteOf :: Traversal a b a b -> (b -> Maybe a) -> a -> b
    """  #214 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def _coconut_where_go_1(y: T.Any) -> T.Any:  #215 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_later(lambda: applied(l, _coconut_where_go_1, y)), _coconut_where_again_0)  #216 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"T": lambda: T})  #216 (line in Coconut source)


    @_coconut_tco  #218 (line in Coconut source)
    def _coconut_where_again_0(y: T.Any) -> T.Any:  #218 (line in Coconut source)
        _coconut_where_m_0 = func(y)  #219 (line in Coconut source)


        if (isinstance)(_coconut_where_m_0, Just):  #218 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_go_1)(_coconut_where_m_0.x)  #218 (line in Coconut source)
        return _coconut_tail_call_of(pure)(y)  #218 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_again_0, None, lambda: {"T": lambda: T})  #218 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_1, x)  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOf)  #211 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def rewrite(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], x: T.Any) -> T.Any:  #222 (line in Coconut source)
    """
    rewrite :: Plated a => (a -> Maybe a) -> a -> a
    -- applies func everywhere until it gives Nothing everywhere
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(rewriteOf)(plate, func, x)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewrite)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def rewriteOn(b: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #230 (line in Coconut source)
    """
    rewriteOn :: Plated a => Setter s t a a -> (a -> Maybe a) -> s -> t
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewrite, func), s)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOn)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def rewriteOnOf(b: Setter, l: Setter, func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], s: T.Any) -> T.Any:  #237 (line in Coconut source)
    """
    rewriteOnOf :: Setter s t a b -> Traversal a b a b -> (b -> Maybe a) -> s -> t
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(over)(b, _coconut_partial(rewriteOf, l, func), s)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteOnOf)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def paraOf(l: Fold, func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    paraOf :: Fold a a -> (a -> [r] -> r) -> a -> r
    """  #247 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def _coconut_where_go_2(y: T.Any) -> T.Any:  #248 (line in Coconut source)
        return _coconut_tail_call_of(_later)(  #249 (line in Coconut source)
            lambda: (fmap)(_coconut_partial(func, y), traverse(_coconut_where_go_2, toListOf(l, y))))  #250 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_2, None, lambda: {"T": lambda: T})  #249 (line in Coconut source)


    return _coconut_tail_call_of(_deeply)(_coconut_where_go_2, x)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(paraOf)  #244 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def para(func: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], x: T.Any) -> T.Any:  #254 (line in Coconut source)
    """
    para :: Plated a => (a -> [r] -> r) -> a -> r
    -- folds a value, where func gets each part and its children's results
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(paraOf)(plate, func, x)  #259 (line in Coconut source)


# With effects (in any monad):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #254 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def transformMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #265 (line in Coconut source)
    """
    transformMOf :: Monad m => Traversal a b a b -> (b -> m b) -> a -> m b
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverseOf(l, _coconut_partial(transformMOf, l, func), x), func)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOf)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def transformM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #272 (line in Coconut source)
    """
    transformM :: (Monad m, Plated a) => (a -> m a) -> a -> m a
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(plate, func, x)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformM)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def transformMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    transformMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m a) -> s -> m t
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformM, func), s)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOn)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def transformMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #286 (line in Coconut source)
    """
    transformMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m b) -> s -> m t
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(transformMOf, l, func), s)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformMOnOf)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def rewriteMOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #293 (line in Coconut source)
    """
    rewriteMOf :: Monad m => Traversal a b a b -> (b -> m (Maybe a)) -> a -> m b
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(transformMOf)(  #297 (line in Coconut source)
        l,  #298 (line in Coconut source)
        lambda y: (bind)(func(y),  #299 (line in Coconut source)
            (lambda m: rewriteMOf(l, func, m.x) if (isinstance)(m, Just) else pure(y))),  #300 (line in Coconut source)
        x)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOf)  #293 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def rewriteM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #306 (line in Coconut source)
    """
    rewriteM :: (Monad m, Plated a) => (a -> m (Maybe a)) -> a -> m a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(rewriteMOf)(plate, func, x)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteM)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def rewriteMOn(b: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #313 (line in Coconut source)
    """
    rewriteMOn :: (Monad m, Plated a) => Traversal s t a a -> (a -> m (Maybe a)) -> s -> m t
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteM, func), s)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOn)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def rewriteMOnOf(b: Traversal, l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #320 (line in Coconut source)
    """
    rewriteMOnOf :: Monad m => Traversal s t a b -> Traversal a b a b -> (b -> m (Maybe a)) -> s -> m t
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(traverseOf)(b, _coconut_partial(rewriteMOf, l, func), s)  #324 (line in Coconut source)


# One part at a time:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewriteMOnOf)  #320 (line in Coconut source)


def contextsOf(l: Traversal, x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #330 (line in Coconut source)
    """
    contextsOf :: Traversal' a a -> a -> [Store a a]
    """  #333 (line in Coconut source)
    return [Store(ident, x),] + [  #334 (line in Coconut source)
        (fmap)(hole.accessor, inner)  #335 (line in Coconut source)
        for hole in holesOf(l, x)  #336 (line in Coconut source)
        for inner in contextsOf(l, hole.position)]  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOf)  #330 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def contexts(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #341 (line in Coconut source)
    """
    contexts :: Plated a => a -> [Store a a]
    -- for each part that universe gives, a Store of it that rebuilds the
    --  whole value with just that part changed: peek(new, store)
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(contextsOf)(plate, x)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contexts)  #341 (line in Coconut source)


def contextsOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #350 (line in Coconut source)
    """
    contextsOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #353 (line in Coconut source)
    return [  #354 (line in Coconut source)
        (fmap)(hole.accessor, inner)  #355 (line in Coconut source)
        for hole in holesOf(b, s)  #356 (line in Coconut source)
        for inner in contextsOf(l, hole.position)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOnOf)  #350 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def contextsOn(b: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #361 (line in Coconut source)
    """
    contextsOn :: Plated a => Traversal s t a a -> s -> [Store a t]
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(contextsOnOf)(b, plate, s)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contextsOn)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def holes(x: T.Any) -> T.List[Store[T.Any, T.Any]]:  #368 (line in Coconut source)
    """
    holes :: Plated a => a -> [Store a a]
    -- contexts, but only for the immediate children
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(plate, x)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #368 (line in Coconut source)


holesOn = holesOf  #376 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def holesOnOf(b: Traversal, l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #379 (line in Coconut source)
    """
    holesOnOf :: Traversal s t a a -> Traversal' a a -> s -> [Store a t]
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(holesOf)(_coconut_forward_compose(l, b), s)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOnOf)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def parts(k: T.Any) -> T.Any:  #386 (line in Coconut source)
    """
    parts :: Plated a => Lens' a [a]
    -- the immediate children, as one list
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(partsOf(plate))(k)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parts)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def deep(l: Traversal) -> Traversal:  #394 (line in Coconut source)
    """
    deep :: Plated s => Traversal s s a b -> Traversal s s a b
    -- l in the outermost parts that it has any foci in
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(deepOf)(plate, l)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deep)  #394 (line in Coconut source)


def composOpFold(  #402 (line in Coconut source)
    unit: T.Any,  #403 (line in Coconut source)
    op: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #404 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #405 (line in Coconut source)
    x: T.Any  #406 (line in Coconut source)
    ) -> T.Any:  #407 (line in Coconut source)
    """
    composOpFold :: Plated a => b -> (b -> b -> b) -> (a -> b) -> a -> b
    """  #410 (line in Coconut source)
    return reduce(lambda acc, child: op(func(child), acc), children(x)[::-1], unit)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composOpFold)  #402 (line in Coconut source)


__all__ = [  #414 (line in Coconut source)
    "Plated",  #415 (line in Coconut source)
    "plate",  #416 (line in Coconut source)
    "uniplate",  #417 (line in Coconut source)
    "children",  #418 (line in Coconut source)
    "cosmosOf",  #419 (line in Coconut source)
    "cosmos",  #420 (line in Coconut source)
    "cosmosOn",  #421 (line in Coconut source)
    "cosmosOnOf",  #422 (line in Coconut source)
    "universeOf",  #423 (line in Coconut source)
    "universe",  #424 (line in Coconut source)
    "universeOn",  #425 (line in Coconut source)
    "universeOnOf",  #426 (line in Coconut source)
    "transformOf",  #427 (line in Coconut source)
    "transform",  #428 (line in Coconut source)
    "transformOn",  #429 (line in Coconut source)
    "transformOnOf",  #430 (line in Coconut source)
    "rewriteOf",  #431 (line in Coconut source)
    "rewrite",  #432 (line in Coconut source)
    "rewriteOn",  #433 (line in Coconut source)
    "rewriteOnOf",  #434 (line in Coconut source)
    "paraOf",  #435 (line in Coconut source)
    "para",  #436 (line in Coconut source)
    "transformMOf",  #437 (line in Coconut source)
    "transformM",  #438 (line in Coconut source)
    "transformMOn",  #439 (line in Coconut source)
    "transformMOnOf",  #440 (line in Coconut source)
    "rewriteMOf",  #441 (line in Coconut source)
    "rewriteM",  #442 (line in Coconut source)
    "rewriteMOn",  #443 (line in Coconut source)
    "rewriteMOnOf",  #444 (line in Coconut source)
    "contextsOf",  #445 (line in Coconut source)
    "contexts",  #446 (line in Coconut source)
    "contextsOnOf",  #447 (line in Coconut source)
    "contextsOn",  #448 (line in Coconut source)
    "holes",  #449 (line in Coconut source)
    "holesOn",  #450 (line in Coconut source)
    "holesOnOf",  #451 (line in Coconut source)
    "parts",  #452 (line in Coconut source)
    "deep",  #453 (line in Coconut source)
    "composOpFold"]  #454 (line in Coconut source)
