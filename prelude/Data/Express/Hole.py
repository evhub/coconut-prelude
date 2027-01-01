#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x975385ac

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Express/Hole.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Hole: variables like other expressions, and holes: variables
without a name, to be filled in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Express.Core import App  #8 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #8 (line in Coconut source)
from prelude.Data.Express.Core import nubValues  #8 (line in Coconut source)
from prelude.Data.Express.Core import typ  #8 (line in Coconut source)
from prelude.Data.Express.Core import undefinedVar  #8 (line in Coconut source)
from prelude.Data.Express.Core import Value  #8 (line in Coconut source)
from prelude.Data.Express.Core import values  #8 (line in Coconut source)
from prelude.Data.Express.Core import var  #8 (line in Coconut source)
from prelude.Data.Express.Utils import variableNamesFromTemplate  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def varAsTypeOf(name: str, e: Expr) -> Expr:  #21 (line in Coconut source)
    """
    varAsTypeOf :: String -> Expr -> Expr
    -- a variable of an expression's type
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(Value)("_" + name, typ(e), undefinedVar)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varAsTypeOf)  #21 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def holeAsTypeOf(e: Expr) -> Expr:  #29 (line in Coconut source)
    """
    holeAsTypeOf :: Expr -> Expr
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of((varAsTypeOf))("", e)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holeAsTypeOf)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def hole(tp: T.Any) -> Expr:  #36 (line in Coconut source)
    """
    hole :: Typeable a => a -> Expr
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(var)("", tp)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hole)  #36 (line in Coconut source)


def isHole(e: Expr) -> bool:  #43 (line in Coconut source)
    """
    isHole :: Expr -> Bool
    """  #46 (line in Coconut source)
    return e.isVar and e.head.name == "_"  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHole)  #43 (line in Coconut source)


def holes(e: Expr) -> _coconut.typing.Sequence[Expr]:  #50 (line in Coconut source)
    """
    holes :: Expr -> [Expr]
    """  #53 (line in Coconut source)
    return [v for v in values(e) if isHole(v)]  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holes)  #50 (line in Coconut source)


def nubHoles(e: Expr) -> _coconut.typing.Sequence[Expr]:  #57 (line in Coconut source)
    return [v for v in nubValues(e) if isHole(v)]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubHoles)  #57 (line in Coconut source)


def hasHole(e: Expr) -> bool:  #60 (line in Coconut source)
    return any(map(isHole, e.nubVars))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasHole)  #60 (line in Coconut source)


def isComplete(e: Expr) -> bool:  #63 (line in Coconut source)
    return not hasHole(e)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComplete)  #63 (line in Coconut source)


def listVars(name: str, tp: T.Any) -> _coconut.typing.Iterable[Expr]:  #66 (line in Coconut source)
    """
    listVars :: Typeable a => String -> a -> [Expr]
    -- x, y, z, x', … for x: as many variables as are asked for
    """  #70 (line in Coconut source)
    return (map)(_coconut_complex_partial(var, {1: tp}, 2, ()), variableNamesFromTemplate(name))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listVars)  #66 (line in Coconut source)


def listVarsAsTypeOf(name: str, e: Expr) -> _coconut.typing.Iterable[Expr]:  #74 (line in Coconut source)
    """
    listVarsAsTypeOf :: String -> Expr -> [Expr]
    """  #77 (line in Coconut source)
    return (map)(_coconut_complex_partial(varAsTypeOf, {1: e}, 2, ()), variableNamesFromTemplate(name))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listVarsAsTypeOf)  #74 (line in Coconut source)


def fill(e: Expr, es: _coconut.typing.Iterable[Expr]) -> Expr:  #81 (line in Coconut source)
    """
    fill :: Expr -> [Expr] -> Expr
    -- fills in the holes, from the left, until an expression has another type
    --  than the next hole's
    """  #86 (line in Coconut source)
    return _fill(e, tuple(es))[0]  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #81 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    def _fill(e: Expr, es: _coconut.typing.Sequence[Expr]) -> (_coconut.typing.Tuple[Expr, _coconut.typing.Sequence[Expr]]):  #90 (line in Coconut source)
        """An expression with its holes filled, and what's left."""  #90 (line in Coconut source)

        if not es:  #93 (line in Coconut source)
            return (e, es)  #93 (line in Coconut source)
        if _coconut.isinstance(e, App):  #94 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #94 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #94 (line in Coconut source)
            _coconut_where_new_func_0, _coconut_where_others_0 = _fill(func, es)  #95 (line in Coconut source)
            _coconut_where_new_arg_0, _coconut_where_rest_0 = _fill(arg, _coconut_where_others_0)  #96 (line in Coconut source)
            return (App(_coconut_where_new_func_0, _coconut_where_new_arg_0), _coconut_where_rest_0)  #94 (line in Coconut source)

        return (es[0], es[1:]) if isHole(e) and e.tp == es[0].tp else (e, es)  #97 (line in Coconut source)


else:  #90 (line in Coconut source)
    @_coconut_match_params('0 e, es', {"e": 'Expr', "es": '_coconut.typing.Sequence[Expr]', "return": '(_coconut.typing.Tuple[Expr, _coconut.typing.Sequence[Expr]])'})  #90 (line in Coconut source)
    def _fill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """An expression with its holes filled, and what's left."""  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("es" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #93 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("es")  #93 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_0  #93 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_match_temp_1  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                e = _coconut_match_set_name_e  #93 (line in Coconut source)
                es = _coconut_match_set_name_es  #93 (line in Coconut source)
                if not es:  #93 (line in Coconut source)

                    return (e, es)  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_0 = False  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("es" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("es")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #94 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, App, 'App', 2, data=False)  #94 (line in Coconut source)
                    _coconut_match_set_name_es = _coconut_match_temp_3  #94 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4[1]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                func = _coconut_match_set_name_func  #94 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #94 (line in Coconut source)
                es = _coconut_match_set_name_es  #94 (line in Coconut source)

                _coconut_where_new_func_0, _coconut_where_others_0 = _fill(func, es)  #95 (line in Coconut source)
                _coconut_where_new_arg_0, _coconut_where_rest_0 = _fill(arg, _coconut_where_others_0)  #96 (line in Coconut source)
                return (App(_coconut_where_new_func_0, _coconut_where_new_arg_0), _coconut_where_rest_0)  #94 (line in Coconut source)


        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("es" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("es")  #97 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_5  #97 (line in Coconut source)
                _coconut_match_set_name_es = _coconut_match_temp_6  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                e = _coconut_match_set_name_e  #97 (line in Coconut source)
                es = _coconut_match_set_name_es  #97 (line in Coconut source)

                return (es[0], es[1:]) if isHole(e) and e.tp == es[0].tp else (e, es)  #97 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




__all__ = [  #100 (line in Coconut source)
    "fill",  #101 (line in Coconut source)
    "hasHole",  #102 (line in Coconut source)
    "hole",  #103 (line in Coconut source)
    "holeAsTypeOf",  #104 (line in Coconut source)
    "holes",  #105 (line in Coconut source)
    "isComplete",  #106 (line in Coconut source)
    "isHole",  #107 (line in Coconut source)
    "listVars",  #108 (line in Coconut source)
    "listVarsAsTypeOf",  #109 (line in Coconut source)
    "nubHoles",  #110 (line in Coconut source)
    "varAsTypeOf"]  #111 (line in Coconut source)
