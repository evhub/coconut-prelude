#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x952a90d2

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Copilot/PrettyPrint.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.PrettyPrint: a specification as it's understood, for reading
(the copilot-prettyprinter package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.show import show  #8 (line in Coconut source)
from prelude.Copilot import Core as _C  #9 (line in Coconut source)
from prelude.Copilot.Core import Expr  #10 (line in Coconut source)
from prelude.Copilot.Core import isArray  #10 (line in Coconut source)
from prelude.Copilot.Core import Spec  #10 (line in Coconut source)


def _infix(op: str, x: str, y: str) -> str:  #13 (line in Coconut source)
    return f"({x} {op} {y})"  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix)  #13 (line in Coconut source)


_PREFIX = {_C.BwNot: "~", _C.Cast: "(cast)", _C.Sign: "signum"}  #16 (line in Coconut source)

_INFIX = {  #18 (line in Coconut source)
    _C.And: "&&", _C.Or: "||", _C.Add: "+", _C.Sub: "-", _C.Mul: "*", _C.Div: "div",  #19 (line in Coconut source)
    _C.Mod: "mod", _C.Fdiv: "/", _C.Pow: "**", _C.Logb: "logBase", _C.Atan2: "atan2",  #20 (line in Coconut source)
    _C.Eq: "==",  #21 (line in Coconut source)
    _C.Ne: "/=",  #22 (line in Coconut source)
    _C.Le: "<=",  #23 (line in Coconut source)
    _C.Ge: ">=",  #24 (line in Coconut source)
    _C.Lt: "<",  #25 (line in Coconut source)
    _C.Gt: ">",  #26 (line in Coconut source)
    _C.BwAnd: "&",  #27 (line in Coconut source)
    _C.BwOr: "|", _C.BwXor: "^", _C.BwShiftL: "<<", _C.BwShiftR: ">>", _C.Index: "!"}  #28 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def ppExpr(expr: Expr) -> str:  #32 (line in Coconut source)
        """
    ppExpr :: Expr a -> Doc
    """  #32 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
            if _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Const, 2)[0] or _C.Const) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Drop, 3)[0] or _C.Drop) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.ExternVar, 3)[0] or _C.ExternVar) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Local, 5)[0] or _C.Local) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Var, 2)[0] or _C.Var) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Label, 3)[0] or _C.Label) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Op1, 2)[0] or _C.Op1) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Op2, 3)[0] or _C.Op2) or _coconut.isinstance(expr, _coconut.unhandled_data_type(_C.Op3, 4)[0] or _C.Op3):  #32 (line in Coconut source)
                pass  #32 (line in Coconut source)
            else:  #32 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #32 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #37 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Const):  #37 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Const)(expr))[1]  #37 (line in Coconut source)
            return show(_coconut_case_x_0)  #37 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Drop) and _coconut.bool():  #38 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[1]  #38 (line in Coconut source)
            assert _coconut_case_item_0 == 0  #38 (line in Coconut source)
            _coconut_case_number_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[2]  #38 (line in Coconut source)
            return f"s{_coconut_case_number_0}"  #38 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Drop):  #39 (line in Coconut source)
            amount = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[1]  #39 (line in Coconut source)
            _coconut_case_number_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Drop)(expr))[2]  #39 (line in Coconut source)
            return f"drop {amount} s{_coconut_case_number_1}"  #39 (line in Coconut source)
        if _coconut.isinstance(expr, _C.ExternVar):  #40 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.ExternVar)(expr))[1]  #40 (line in Coconut source)
            return f"Ext_{_coconut_case_name_0}"  #40 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Local):  #41 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[2]  #41 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[3]  #41 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Local)(expr))[4]  #41 (line in Coconut source)
            return f'local "{_coconut_case_name_1}" = {ppExpr(_coconut_case_x_1)}\nin {ppExpr(_coconut_case_y_0)}'  #41 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Var):  #42 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Var)(expr))[1]  #42 (line in Coconut source)
            return f'var "{_coconut_case_name_2}"'  #42 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Label):  #43 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(_C.Label)(expr))[1]  #43 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Label)(expr))[2]  #43 (line in Coconut source)
            return f'label "{text}" {ppExpr(_coconut_case_x_2)}'  #43 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op1) and _coconut.bool():  #44 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[0]  #44 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _C.GetField)  #44 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.GetField)(_coconut_case_item_1))[2]  #44 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[1]  #44 (line in Coconut source)
            return _infix("#", ppExpr(_coconut_case_x_3), _coconut_case_name_3)  #44 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op1):  #45 (line in Coconut source)
            _coconut_case_op_0 = _coconut_sentinel  #45 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op1)(expr))[1]  #45 (line in Coconut source)
            return (f"{_PREFIX.get(type(_coconut_case_op_0), type(_coconut_case_op_0).__name__.lower())} {ppExpr(_coconut_case_x_4)}")  #46 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2) and _coconut.bool():  #48 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[0]  #48 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _C.UpdateField)  #48 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.UpdateField)(_coconut_case_item_2))[2]  #48 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #48 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #48 (line in Coconut source)
            return (f"({ppExpr(_coconut_case_x_5)} ## {_coconut_case_name_4} =: {ppExpr(_coconut_case_y_1)})")  #49 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op2):  #51 (line in Coconut source)
            _coconut_case_op_1 = _coconut_sentinel  #51 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[1]  #51 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op2)(expr))[2]  #51 (line in Coconut source)
            return _infix(_INFIX[type(_coconut_case_op_1)], ppExpr(_coconut_case_x_6), ppExpr(_coconut_case_y_2))  #51 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op3) and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[0]  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _C.Mux)  #52 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #52 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #52 (line in Coconut source)
            _coconut_case_z_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #52 (line in Coconut source)
            return (f"(if {ppExpr(_coconut_case_x_7)} then {ppExpr(_coconut_case_y_3)} else {ppExpr(_coconut_case_z_0)})")  #53 (line in Coconut source)
        if _coconut.isinstance(expr, _C.Op3):  #55 (line in Coconut source)
            _coconut_case_x_8 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[1]  #55 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[2]  #55 (line in Coconut source)
            _coconut_case_z_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Op3)(expr))[3]  #55 (line in Coconut source)
            return f"({ppExpr(_coconut_case_x_8)} !! {ppExpr(_coconut_case_y_4)} =: {ppExpr(_coconut_case_z_1)})"  #55 (line in Coconut source)


        raise _coconut.NotImplementedError  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('1 expr', {"expr": 'Expr', "return": 'str'})  #32 (line in Coconut source)
    def ppExpr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    ppExpr :: Expr a -> Doc
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        if not TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #37 (line in Coconut source)
            if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #37 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_4, _C.Const):  #37 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _C.Const, '_C.Const', 2)  # type: _coconut_matched_fields  #37 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #37 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[1]  #37 (line in Coconut source)
                        if not _coconut_match_kwargs:  #37 (line in Coconut source)
                            _coconut_match_check_0 = True  #37 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #37 (line in Coconut source)
                        _coconut_match_check_0 = None  #37 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, _C.Const, '_C.Const', 2, ())  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)

                return _coconut_tail_call_of(show)(x)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if not TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_isinstance(_coconut_match_args[0], _C.Drop)) if _coconut_match_args_len == 1 else False  #38 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_6, _C.Drop)):  #38 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_6, _C.Drop, '_C.Drop', 3)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] == 0):  #38 (line in Coconut source)
                            _coconut_match_set_name_number = _coconut_match_temp_0[2]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #38 (line in Coconut source)
                            _coconut_match_check_0 = None  #38 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, _C.Drop, '_C.Drop', 3, ())  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    number = _coconut_match_set_name_number  #38 (line in Coconut source)

                    return f"s{number}"  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_7, _C.Drop)):  #39 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, _C.Drop, '_C.Drop', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_amount = _coconut_match_temp_8[1]  #39 (line in Coconut source)
                            _coconut_match_set_name_number = _coconut_match_temp_8[2]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, _C.Drop, '_C.Drop', 3, ())  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    amount = _coconut_match_set_name_amount  #39 (line in Coconut source)
                    number = _coconut_match_set_name_number  #39 (line in Coconut source)

                    return f"drop {amount} s{number}"  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_9, _C.ExternVar):  #40 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, _C.ExternVar, '_C.ExternVar', 3)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[1]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #40 (line in Coconut source)
                        _coconut_match_check_0 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, _C.ExternVar, '_C.ExternVar', 3, ())  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                name = _coconut_match_set_name_name  #40 (line in Coconut source)

                return f"Ext_{name}"  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _C.Local):  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _C.Local, '_C.Local', 5)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12[2]  #41 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[3]  #41 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12[4]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #41 (line in Coconut source)
                        _coconut_match_check_0 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, _C.Local, '_C.Local', 5, ())  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                name = _coconut_match_set_name_name  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)
                y = _coconut_match_set_name_y  #41 (line in Coconut source)

                return f'local "{name}" = {ppExpr(x)}\nin {ppExpr(y)}'  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _C.Var):  #42 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _C.Var, '_C.Var', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_14[1]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, _C.Var, '_C.Var', 2, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                name = _coconut_match_set_name_name  #42 (line in Coconut source)

                return f'var "{name}"'  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_15, _C.Label):  #43 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _C.Label, '_C.Label', 3)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_16[1]  #43 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[2]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, _C.Label, '_C.Label', 3, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                text = _coconut_match_set_name_text  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)

                return f'label "{text}" {ppExpr(x)}'  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if not TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_isinstance(_coconut_match_args[0], _C.Op1)) if _coconut_match_args_len == 1 else False  #44 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_17, _C.Op1)):  #44 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_17, _C.Op1, '_C.Op1', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                            if _coconut_isinstance(_coconut_match_temp_18, _C.GetField):  #44 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, _C.GetField, '_C.GetField', 3)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #44 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_19[2]  #44 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                        _coconut_match_check_0 = True  #44 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #44 (line in Coconut source)
                                    _coconut_match_check_0 = None  #44 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_18, _C.GetField, '_C.GetField', 3, ())  #44 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #44 (line in Coconut source)
                            _coconut_match_check_0 = None  #44 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, _C.Op1, '_C.Op1', 2, ())  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    name = _coconut_match_set_name_name  #44 (line in Coconut source)
                    x = _coconut_match_set_name_x  #44 (line in Coconut source)

                    return _coconut_tail_call_of(_infix)("#", ppExpr(x), name)  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #45 (line in Coconut source)
                if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_20, _C.Op1)):  #45 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _C.Op1, '_C.Op1', 2) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #45 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_21[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[1]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #45 (line in Coconut source)
                            _coconut_match_check_0 = None  #45 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_20, _C.Op1, '_C.Op1', 2, ())  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    op = _coconut_match_set_name_op  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)

                    return (f"{_PREFIX.get(type(op), type(op).__name__.lower())} {ppExpr(x)}")  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if not TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_isinstance(_coconut_match_args[0], _C.Op2)) if _coconut_match_args_len == 1 else False  #48 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_22, _C.Op2)):  #48 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_22, _C.Op2, '_C.Op2', 3)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #48 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_2[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[1]  #48 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_2[2]  #48 (line in Coconut source)
                            if _coconut_isinstance(_coconut_match_temp_23, _C.UpdateField):  #48 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, _C.UpdateField, '_C.UpdateField', 3)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #48 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_24[2]  #48 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #48 (line in Coconut source)
                                    _coconut_match_check_0 = None  #48 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_23, _C.UpdateField, '_C.UpdateField', 3, ())  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, _C.Op2, '_C.Op2', 3, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    name = _coconut_match_set_name_name  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)
                    y = _coconut_match_set_name_y  #48 (line in Coconut source)

                    return (f"({ppExpr(x)} ## {name} =: {ppExpr(y)})")  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_25, _C.Op2)):  #51 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, _C.Op2, '_C.Op2', 3) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_25 else _coconut_match_temp_25  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_26[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[1]  #51 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_26[2]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #51 (line in Coconut source)
                            _coconut_match_check_0 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_25, _C.Op2, '_C.Op2', 3, ())  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    op = _coconut_match_set_name_op  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)

                    return _coconut_tail_call_of(_infix)(_INFIX[type(op)], ppExpr(x), ppExpr(y))  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if not TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut_isinstance(_coconut_match_args[0], _C.Op3)) if _coconut_match_args_len == 1 else False  #52 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_27, _C.Op3)):  #52 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_27, _C.Op3, '_C.Op3', 4)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #52 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_3[0]  #52 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[1]  #52 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[2]  #52 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_3[3]  #52 (line in Coconut source)
                            if _coconut_isinstance(_coconut_match_temp_28, _C.Mux):  #52 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, _C.Mux, '_C.Mux', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                                if _coconut_match_temp_29 is not None:  #52 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                        _coconut_match_check_0 = True  #52 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #52 (line in Coconut source)
                                    _coconut_match_check_0 = None  #52 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_28, _C.Mux, '_C.Mux', 1, ())  #52 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #52 (line in Coconut source)
                            _coconut_match_check_0 = None  #52 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, _C.Op3, '_C.Op3', 4, ())  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)
                    y = _coconut_match_set_name_y  #52 (line in Coconut source)
                    z = _coconut_match_set_name_z  #52 (line in Coconut source)

                    return (f"(if {ppExpr(x)} then {ppExpr(y)} else {ppExpr(z)})")  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_30, _C.Op3)):  #55 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, _C.Op3, '_C.Op3', 4) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #55 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[1]  #55 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_31[2]  #55 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_31[3]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #55 (line in Coconut source)
                            _coconut_match_check_0 = None  #55 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, _C.Op3, '_C.Op3', 4, ())  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    y = _coconut_match_set_name_y  #55 (line in Coconut source)
                    z = _coconut_match_set_name_z  #55 (line in Coconut source)

                    return f"({ppExpr(x)} !! {ppExpr(y)} =: {ppExpr(z)})"  #55 (line in Coconut source)



        if not _coconut_match_check_0:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ppExpr', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #32 (line in Coconut source)




if TYPE_CHECKING:  #58 (line in Coconut source)
    def _type(tp: T.Any) -> str:  #58 (line in Coconut source)

        _coconut_case_tp_0 = tp  #60 (line in Coconut source)
        if _coconut_case_tp_0 is bool:  #60 (line in Coconut source)
            return "Bool"  #60 (line in Coconut source)
        _coconut_case_tp_1 = tp  #61 (line in Coconut source)
        if _coconut_case_tp_1 is float:  #61 (line in Coconut source)
            return "Double"  #61 (line in Coconut source)
        _coconut_case_tp_2 = tp  #62 (line in Coconut source)
        if isArray(_coconut_case_tp_2):  #62 (line in Coconut source)
            _coconut_where_size_0, _coconut_where_element_0 = _C.arrayParts(_coconut_case_tp_2)  #63 (line in Coconut source)
            return f"Array_{_coconut_where_size_0}_{_type(_coconut_where_element_0)}"  #62 (line in Coconut source)

        _coconut_case_tp_3 = _coconut_sentinel  #64 (line in Coconut source)
        return _coconut_case_tp_3.__name__  #64 (line in Coconut source)


else:  #58 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'str'})  #58 (line in Coconut source)
    def _type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #60 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_32  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #60 (line in Coconut source)
                if tp is bool:  #60 (line in Coconut source)

                    return "Bool"  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #61 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_33  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #61 (line in Coconut source)
                if tp is float:  #61 (line in Coconut source)

                    return "Double"  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #62 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_34  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #62 (line in Coconut source)
                if isArray(tp):  #62 (line in Coconut source)

                    _coconut_where_size_0, _coconut_where_element_0 = _C.arrayParts(tp)  #63 (line in Coconut source)
                    return f"Array_{_coconut_where_size_0}_{_type(_coconut_where_element_0)}"  #62 (line in Coconut source)

                else:  #62 (line in Coconut source)
                    _coconut_match_check_1 = False  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #64 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_35  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #64 (line in Coconut source)

                return tp.__name__  #64 (line in Coconut source)



        if _coconut_match_check_1 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




def _stream(stream: _C.Stream) -> str:  #67 (line in Coconut source)
    _coconut_where_values_0 = ",".join(map(show, stream.streamBuffer))  #69 (line in Coconut source)


    return f"({_type(stream.streamExprType)}) s{stream.streamId} = [{_coconut_where_values_0}] ++ {ppExpr(stream.streamExpr)}"  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream)  #67 (line in Coconut source)


def _trigger(trigger: _C.Trigger) -> str:  #72 (line in Coconut source)
    _coconut_where_args_0 = "".join([  #75 (line in Coconut source)
        f"  arg {ppExpr(arg.uExprExpr)}{',' if i < len(trigger.triggerArgs) else ''}\n"  #76 (line in Coconut source)
        for i, arg in enumerate(trigger.triggerArgs, 1)])  #77 (line in Coconut source)


    return (f'trigger "{trigger.triggerName}" = {ppExpr(trigger.triggerGuard)} [\n{_coconut_where_args_0}  ]')  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trigger)  #72 (line in Coconut source)


def _observer(observer: _C.Observer) -> str:  #81 (line in Coconut source)
    return f'observer "{observer.observerName}" = {ppExpr(observer.observerExpr)}'  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_observer)  #81 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    def _prop(prop: _C.Prop) -> str:  #85 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #85 (line in Coconut source)
            if _coconut.isinstance(prop, _coconut.unhandled_data_type(_C.Forall, 1)[0] or _C.Forall) or _coconut.isinstance(prop, _coconut.unhandled_data_type(_C.Exists, 1)[0] or _C.Exists):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(prop)  #85 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, _C.Forall, '_C.Forall', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, _C.Exists, '_C.Exists', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut.isinstance(prop, _C.Forall):  #87 (line in Coconut source)
            _coconut_case_expr_0 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Forall)(prop))[0]  #87 (line in Coconut source)
            return f"forall ({ppExpr(_coconut_case_expr_0)})"  #87 (line in Coconut source)
        if _coconut.isinstance(prop, _C.Exists):  #88 (line in Coconut source)
            _coconut_case_expr_1 = _coconut.data_fields_tuple(_coconut.fields_of(_C.Exists)(prop))[0]  #88 (line in Coconut source)
            return f"exists ({ppExpr(_coconut_case_expr_1)})"  #88 (line in Coconut source)


        raise _coconut.NotImplementedError  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_match_params('1 prop', {"prop": '_C.Prop', "return": 'str'})  #85 (line in Coconut source)
    def _prop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_2:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_36, _C.Forall):  #87 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _C.Forall, '_C.Forall', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_37[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_2 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #87 (line in Coconut source)
                        _coconut_match_check_2 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, _C.Forall, '_C.Forall', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_2:  #87 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #87 (line in Coconut source)

                return f"forall ({ppExpr(expr)})"  #87 (line in Coconut source)

        if not _coconut_match_check_2:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_38, _C.Exists):  #88 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, _C.Exists, '_C.Exists', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_39[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_2 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #88 (line in Coconut source)
                        _coconut_match_check_2 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_38, _C.Exists, '_C.Exists', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_2:  #88 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #88 (line in Coconut source)

                return f"exists ({ppExpr(expr)})"  #88 (line in Coconut source)



        if not _coconut_match_check_2:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prop', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #85 (line in Coconut source)




def _property(found: _C.Property) -> str:  #91 (line in Coconut source)
    return f'property "{found.propertyName}" = {_prop(found.propertyProp)}'  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_property)  #91 (line in Coconut source)


def prettyPrint(spec: Spec) -> str:  #95 (line in Coconut source)
    """
    prettyPrint :: Spec -> String
    """  #98 (line in Coconut source)
    return "\n".join([  #99 (line in Coconut source)
        *map(_stream, spec.specStreams),  #100 (line in Coconut source)
        *map(_trigger, spec.specTriggers),  #101 (line in Coconut source)
        *map(_observer, spec.specObservers),  #102 (line in Coconut source)
        *map(_property, spec.specProperties)  #103 (line in Coconut source)
        ]) + "\n"  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrint)  #95 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "ppExpr",  #108 (line in Coconut source)
    "prettyPrint"]  #109 (line in Coconut source)
