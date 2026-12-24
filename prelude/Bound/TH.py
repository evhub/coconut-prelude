#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae0f9db1

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Bound/TH.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Bound.TH (the bound package): the Monad of a language's terms, from their types.
(Haskell's needs Template Haskell.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.deriving import _set_attr  #9 (line in Coconut source)
from prelude.base.deriving import constructors_of  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Foldable  #9 (line in Coconut source)
from prelude.base.deriving import Functor  #9 (line in Coconut source)
from prelude.base.deriving import Traversable  #9 (line in Coconut source)
from prelude.base.fields import Constant  #17 (line in Coconut source)
from prelude.base.fields import Element  #17 (line in Coconut source)
from prelude.base.fields import Inside  #17 (line in Coconut source)
from prelude.base.fields import Parts  #17 (line in Coconut source)
from prelude.base.fields import Perhaps  #17 (line in Coconut source)
from prelude.base.fields import Result  #17 (line in Coconut source)
from prelude.base.fields import Shape  #17 (line in Coconut source)
from prelude.base.fields import shapes_of  #17 (line in Coconut source)
from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.Bound.Class import boundBind  #28 (line in Coconut source)


def makeBound(tp: T.Any) -> None:  #31 (line in Coconut source)
    """
    makeBound :: Name -> DecsQ
    -- makes a type of terms a Monad, whose variables are the constructor with
    --  only a variable in it, and whose bind substitutes terms for variables

    It also derives Functor, Foldable, and Traversable, for those that the type
    doesn't have yet. The other constructors can have terms, Scopes of them, and
    lists and tuples of either.
    """  #40 (line in Coconut source)
    constructors = constructors_of(tp)  #41 (line in Coconut source)
    shapes = {con: shapes_of(con) for con in constructors}  #42 (line in Coconut source)
    variables = [con for con in constructors if shapes[con] == (Element(),)]  #43 (line in Coconut source)
    if len(variables) != 1:  #44 (line in Coconut source)
        raise TypeError(  #45 (line in Coconut source)
            f"makeBound: {tp.__name__} needs one constructor for its variables, such as data V(name: A)")  #46 (line in Coconut source)
    variable = variables[0]  #48 (line in Coconut source)

    def set_methods(con: T.Any) -> None:  #50 (line in Coconut source)
        @_coconut_tco  #51 (line in Coconut source)
        def bound(self: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #51 (line in Coconut source)
            if con is variable:  #52 (line in Coconut source)
                return _coconut_tail_call_of((asTypeOf))(func(*tuple.__iter__(self)), self)  #52 (line in Coconut source)
            return _coconut_tail_call_of(con)(  #53 (line in Coconut source)
                    *map(  #54 (line in Coconut source)
                        lambda shape, x: _bind_in(shape, func, x),  #55 (line in Coconut source)
                        shapes[con],  #56 (line in Coconut source)
                        tuple.__iter__(self)))  #57 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #51 (line in Coconut source)


        _set_attr(con, "__bind__", bound)  #62 (line in Coconut source)
        _set_attr(con, "__pure__", staticmethod(variable))  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_methods, None, lambda: {"T": lambda: T})  #50 (line in Coconut source)


    consume(map(set_methods, constructors))  #65 (line in Coconut source)
    if not (defines)(variable, "__fmap__"):  #66 (line in Coconut source)
        deriving(Functor)(tp)  #67 (line in Coconut source)
    if not (defines)(variable, "__toList__"):  #68 (line in Coconut source)
        deriving(Foldable)(tp)  #69 (line in Coconut source)
    if not (defines)(variable, "__traverse__"):  #70 (line in Coconut source)
        deriving(Traversable)(tp)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeBound)  #31 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _bind_in(shape: Shape, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #74 (line in Coconut source)
        """Substitutes in each of the terms and scopes in a value."""  #74 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #74 (line in Coconut source)
            if _coconut.isinstance(shape, _coconut.unhandled_data_type(Constant, 0)[0] or Constant) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Element, 0)[0] or Element) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Inside, 1)[0] or Inside) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Parts, 1)[0] or Parts) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Perhaps, 1)[0] or Perhaps) or _coconut.isinstance(shape, _coconut.unhandled_data_type(Result, 2)[0] or Result):  #74 (line in Coconut source)
                pass  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(shape)  #74 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Constant, 'Constant', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Parts, 'Parts', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Constant, _coconut.typing.cast(Constant, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(shape, _coconut_case_instance_0):  #77 (line in Coconut source)
            return x  #77 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #78 (line in Coconut source)
        if _coconut.is_instance(shape, _coconut_case_instance_1):  #78 (line in Coconut source)
            raise TypeError("makeBound: a variable has to be in a constructor of its own")  #79 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #80 (line in Coconut source)
        if _coconut.isinstance(shape, Inside) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Inside)(shape)[0]  #80 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_2)  #80 (line in Coconut source)
            _coconut_case_x_0 = x  #80 (line in Coconut source)
            if (defines)(_coconut_case_x_0, "__boundBind__"):  #80 (line in Coconut source)
                return boundBind(_coconut_case_x_0, func)  #80 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.isinstance(shape, Inside) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #81 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Inside)(shape)[0]  #81 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_3)  #81 (line in Coconut source)
            return (bind)(_coconut_case_x_1, func)  #81 (line in Coconut source)
        if _coconut.isinstance(shape, Inside):  #82 (line in Coconut source)
            _coconut_case_shape_0 = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_case_xs_0 = x  #82 (line in Coconut source)
            return fmap(_coconut_partial(_bind_in, _coconut_case_shape_0, func), _coconut_case_xs_0)  #82 (line in Coconut source)
        if _coconut.isinstance(shape, Parts):  #84 (line in Coconut source)
            shapes = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_case_xs_1 = x  #84 (line in Coconut source)
            return tuple(  #83 (line in Coconut source)
                map(lambda shape, x: _bind_in(shape, func, x), shapes, _coconut_case_xs_1))  #84 (line in Coconut source)
        _coconut_case_item_2 = x  #86 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps) and _coconut.bool():  #86 (line in Coconut source)
            assert _coconut_case_item_2 is None  #86 (line in Coconut source)
            return None  #86 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps):  #87 (line in Coconut source)
            _coconut_case_shape_1 = _coconut_case_x_2 = _coconut_sentinel  #87 (line in Coconut source)
            return _bind_in(_coconut_case_shape_1, func, _coconut_case_x_2)  #87 (line in Coconut source)
        if _coconut.isinstance(shape, Result):  #88 (line in Coconut source)
            f = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_case_shape_2 = _coconut.fields_of(Result)(shape)[1]  #88 (line in Coconut source)
            return _coconut_base_compose(f, (_coconut_partial(_bind_in, _coconut_case_shape_2, func), 0, False))  #88 (line in Coconut source)


        raise _coconut.NotImplementedError  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('1 shape, func, x', {"shape": 'Shape', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #75 (line in Coconut source)
    def _bind_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """Substitutes in each of the terms and scopes in a value."""  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Constant):  #77 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Constant, 'Constant', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #77 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)

                return x  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 3:  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #78 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Element):  #78 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Element, 'Element', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)

                raise TypeError("makeBound: a variable has to be in a constructor of its own")  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Inside):  #80 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_5, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_6  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #80 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Element):  #80 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Element, 'Element', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                if (defines)(x, "__boundBind__"):  #80 (line in Coconut source)

                    return _coconut_tail_call_of(boundBind)(x, func)  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #81 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Inside):  #81 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_11, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_12  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #81 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #81 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14[0]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_15, Element):  #81 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Element, 'Element', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_16 is not None:  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                func = _coconut_match_set_name_func  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)

                return _coconut_tail_call_of((bind))(x, func)  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #82 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Inside):  #82 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_17, Inside, 'Inside', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_18  #82 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #82 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_20[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #82 (line in Coconut source)
                func = _coconut_match_set_name_func  #82 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #82 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_bind_in, shape, func), xs)  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Parts):  #83 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, Parts, 'Parts', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_22  #83 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_23  #83 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_shapes = _coconut_match_temp_24[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                shapes = _coconut_match_set_name_shapes  #83 (line in Coconut source)
                func = _coconut_match_set_name_func  #83 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #83 (line in Coconut source)

                return tuple(  #83 (line in Coconut source)
                    map(lambda shape, x: _bind_in(shape, func, x), shapes, xs))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3:  #86 (line in Coconut source)
                if _coconut_match_args[2] is None:  #86 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Perhaps):  #86 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #86 (line in Coconut source)
                            if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return None  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #87 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Perhaps):  #87 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, Perhaps, 'Perhaps', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_28  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #87 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_30[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #87 (line in Coconut source)
                func = _coconut_match_set_name_func  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return _coconut_tail_call_of(_bind_in)(shape, func, x)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("f" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #88 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("f")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Result):  #88 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_31, Result, 'Result', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_32  #88 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_33  #88 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_34[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #88 (line in Coconut source)
                func = _coconut_match_set_name_func  #88 (line in Coconut source)
                f = _coconut_match_set_name_f  #88 (line in Coconut source)

                return _coconut_base_compose(f, (_coconut_partial(_bind_in, shape, func), 0, False))  #88 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bind_in:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




__all__ = [  #91 (line in Coconut source)
    "makeBound",]  #92 (line in Coconut source)
