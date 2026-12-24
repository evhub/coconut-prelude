#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2596d5d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Dhall/Diff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Diff (the dhall package): how two expressions differ, without the parts
that are the same.

    diff(expected, actual)      # such as

    { host : …
    , port : - Natural
             + Text
    , …
    }
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.Dhall.Eval import alphaNormalize  #16 (line in Coconut source)
from prelude.Dhall.Pretty import prettyExpr  #17 (line in Coconut source)
from prelude.Dhall.Pretty import prettyLabel  #17 (line in Coconut source)
from prelude.Dhall.Syntax import App  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #18 (line in Coconut source)
from prelude.Dhall.Syntax import denote  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #18 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #18 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Some  #18 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #18 (line in Coconut source)
from prelude.Prettyprinter import align  #19 (line in Coconut source)
from prelude.Prettyprinter import _cat  #19 (line in Coconut source)
from prelude.Prettyprinter import defaultLayoutOptions  #19 (line in Coconut source)
from prelude.Prettyprinter import Doc  #19 (line in Coconut source)
from prelude.Prettyprinter import hardline  #19 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  #19 (line in Coconut source)
from prelude.Prettyprinter import renderString  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def diff(expected: Expr, actual: Expr) -> str:  #22 (line in Coconut source)
    """
    diffNormalized :: (Eq a, Pretty a) => Expr s a -> Expr s a -> Doc Ann
    -- the differences of two expressions, which should be in normal form
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of((renderString))(  #27 (line in Coconut source)
        (layoutPretty)(defaultLayoutOptions,  #29 (line in Coconut source)
        _diff(denote(expected), denote(actual))))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #22 (line in Coconut source)


_SAME = _cat("…")  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _diff(x: Expr, y: Expr) -> Doc:  #37 (line in Coconut source)
    if alphaNormalize(x) == alphaNormalize(y):  #37 (line in Coconut source)
        return _SAME  #37 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(x, y)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff)  #37 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _inside(x: Expr, y: Expr) -> Doc:  #40 (line in Coconut source)
        """
    The parts that differ of two expressions of the same kind, or else both of
    them. (A decoder's type can have a ? for either of two types, and a _ for any.)
    """  #40 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        if _coconut.isinstance(x, Builtin) and _coconut.bool():  #46 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Builtin)(x)[0]  #46 (line in Coconut source)
            assert _coconut_case_item_0 == "_"  #46 (line in Coconut source)
            return _SAME  #46 (line in Coconut source)
        if _coconut.isinstance(x, Op) and _coconut.bool():  #47 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Op)(x)[0]  #47 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #47 (line in Coconut source)
            _coconut_case_a_0 = _coconut.fields_of(Op)(x)[1]  #47 (line in Coconut source)
            _coconut_case_b_0 = _coconut.fields_of(Op)(x)[2]  #47 (line in Coconut source)
            _coconut_case_x_0 = x  #47 (line in Coconut source)
            return _SAME if _SAME in (_diff(_coconut_case_a_0, y), _diff(_coconut_case_b_0, y)) else _both(prettyExpr(_coconut_case_x_0), prettyExpr(y))  #47 (line in Coconut source)
        if _coconut.isinstance(x, Record) and _coconut.isinstance(y, Record):  #48 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.fields_of(Record)(x)[0]  #48 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.fields_of(Record)(y)[0]  #48 (line in Coconut source)
            return _fields("{", ":", "}", _coconut_case_xs_0, _coconut_case_ys_0)  #48 (line in Coconut source)
        if _coconut.isinstance(x, RecordLit) and _coconut.isinstance(y, RecordLit):  #49 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.fields_of(RecordLit)(x)[0]  #49 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.fields_of(RecordLit)(y)[0]  #49 (line in Coconut source)
            return _fields("{", "=", "}", _coconut_case_xs_1, _coconut_case_ys_1)  #49 (line in Coconut source)
        if _coconut.isinstance(x, Union) and _coconut.isinstance(y, Union):  #50 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.fields_of(Union)(x)[0]  #50 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.fields_of(Union)(y)[0]  #50 (line in Coconut source)
            return _fields("<", ":", ">", _coconut_case_xs_2, _coconut_case_ys_2)  #50 (line in Coconut source)
        if _coconut.isinstance(x, ListLit) and _coconut.isinstance(y, ListLit):  #51 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.fields_of(ListLit)(x)[1]  #51 (line in Coconut source)
            _coconut_case_ys_3 = _coconut.fields_of(ListLit)(y)[1]  #51 (line in Coconut source)
            if len(_coconut_case_xs_3) == len(_coconut_case_ys_3) and _coconut_case_xs_3:  #51 (line in Coconut source)
                return _around([_diff(x, y) for x, y in zip(_coconut_case_xs_3, _coconut_case_ys_3)], lambda items: _listed("[", ",", "]", items))  #52 (line in Coconut source)
        if _coconut.isinstance(x, Some) and _coconut.isinstance(y, Some):  #53 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(Some)(x)[0]  #53 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(Some)(y)[0]  #53 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
            else:  #54 (line in Coconut source)
                @_coconut_tco  #54 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #54 (line in Coconut source)
                        inner = _coconut_sentinel  #54 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #54 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #54 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                    if _coconut_match_check_0:  #54 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #54 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Some(x), Some(y)) = _around([_diff(x, y)], def ([inner]) => _cat("Some ", inner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #54 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(Some(x), Some(y)) = _around([_diff(x, y)], def ([inner]) => _cat("Some ", inner))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                    return _coconut_tail_call_of(_cat)("Some ", inner)  #54 (line in Coconut source)

            return _around([_diff(_coconut_case_x_1, _coconut_case_y_0),], ((lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #53 (line in Coconut source)
        if _coconut.isinstance(x, App) and _coconut.isinstance(y, App):  #54 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #54 (line in Coconut source)
            f = _coconut.fields_of(App)(x)[0]  #54 (line in Coconut source)
            g = _coconut.fields_of(App)(y)[0]  #54 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(App)(y)[1]  #54 (line in Coconut source)
            if f == g:  #54 (line in Coconut source)
                if TYPE_CHECKING:  #55 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    @_coconut_tco  #55 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
                        _coconut_match_check_1 = False  #55 (line in Coconut source)
                        if TYPE_CHECKING:  #55 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #55 (line in Coconut source)
                            inner = _coconut_sentinel  #55 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_args[0]  #55 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #55 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                    _coconut_match_check_1 = True  #55 (line in Coconut source)
                        if _coconut_match_check_1:  #55 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #55 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #55 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(App(f, x), App(g, y) if f == g) = _around([_diff(x, y)], def ([inner]) => _cat(prettyExpr(f), " ", inner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
                        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(App(f, x), App(g, y) if f == g) = _around([_diff(x, y)], def ([inner]) => _cat(prettyExpr(f), " ", inner))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                        return _coconut_tail_call_of(_cat)(prettyExpr(f), " ", inner)  #55 (line in Coconut source)

                return _around([_diff(_coconut_case_x_2, _coconut_case_y_1),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #54 (line in Coconut source)
        if _coconut.isinstance(x, Pi) and _coconut.isinstance(y, Pi):  #55 (line in Coconut source)
            _coconut_case_a_1 = _coconut_sentinel  #55 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(Pi)(x)[2]  #55 (line in Coconut source)
            _coconut_case_b_1 = _coconut.fields_of(Pi)(y)[1]  #55 (line in Coconut source)
            _coconut_case_y_2 = _coconut.fields_of(Pi)(y)[2]  #55 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(align(_cat("  ", domain  #58 (line in Coconut source)
                    , hardline, "→ "  #59 (line in Coconut source)
                    , result))) for  #58 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
            else:  #58 (line in Coconut source)
                @_coconut_tco  #58 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                    _coconut_match_check_2 = False  #58 (line in Coconut source)
                    if TYPE_CHECKING:  #58 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_sentinel  #58 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #58 (line in Coconut source)
                        domain = _coconut_sentinel  #58 (line in Coconut source)
                        result = _coconut_sentinel  #58 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #58 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #58 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_match_temp_2[0]  #58 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_2[1]  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_2 = True  #58 (line in Coconut source)
                    if _coconut_match_check_2:  #58 (line in Coconut source)
                        domain = _coconut_match_set_name_domain  #58 (line in Coconut source)
                        result = _coconut_match_set_name_result  #58 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #58 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pi(_, a, x), Pi(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                    if _coconut_match_check_2 is False:  #58 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(Pi(_, a, x), Pi(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                    return _coconut_tail_call_of(align)(_cat("  ", domain  #58 (line in Coconut source)
                        , hardline, "→ ", result))  #59 (line in Coconut source)

            return _around([_diff(_coconut_case_a_1, _coconut_case_b_1), _diff(_coconut_case_x_3, _coconut_case_y_2)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #55 (line in Coconut source)
                "  ", domain, hardline, "→ ", result))) for  #56 (line in Coconut source)
                [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #55 (line in Coconut source)
        if _coconut.isinstance(x, Lam) and _coconut.isinstance(y, Lam):  #58 (line in Coconut source)
            _coconut_case_a_2 = _coconut_sentinel  #58 (line in Coconut source)
            _coconut_case_x_4 = _coconut.fields_of(Lam)(x)[2]  #58 (line in Coconut source)
            _coconut_case_b_2 = _coconut.fields_of(Lam)(y)[1]  #58 (line in Coconut source)
            _coconut_case_y_3 = _coconut.fields_of(Lam)(y)[2]  #58 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(align(_cat("λ(… : ", domain, ")", hardline, "→ ", result))) for [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                @_coconut_tco  #61 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #61 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
                    _coconut_match_check_3 = False  #61 (line in Coconut source)
                    if TYPE_CHECKING:  #61 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_sentinel  #61 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #61 (line in Coconut source)
                        domain = _coconut_sentinel  #61 (line in Coconut source)
                        result = _coconut_sentinel  #61 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #61 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #61 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_match_temp_3[0]  #61 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_3[1]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_3 = True  #61 (line in Coconut source)
                    if _coconut_match_check_3:  #61 (line in Coconut source)
                        domain = _coconut_match_set_name_domain  #61 (line in Coconut source)
                        result = _coconut_match_set_name_result  #61 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #61 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Lam(_, a, x), Lam(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
                    if _coconut_match_check_3 is False:  #61 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(Lam(_, a, x), Lam(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)
                    return _coconut_tail_call_of(align)(_cat("λ(… : ", domain, ")", hardline, "→ ", result))  #61 (line in Coconut source)

            return _around([_diff(_coconut_case_a_2, _coconut_case_b_2), _diff(_coconut_case_x_4, _coconut_case_y_3)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #58 (line in Coconut source)
                "λ(… : ", domain, ")", hardline, "→ ", result))) for  #59 (line in Coconut source)
                [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #58 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_4 = _coconut_sentinel  #61 (line in Coconut source)
        return _both(prettyExpr(_coconut_case_x_5), prettyExpr(_coconut_case_y_4))  #61 (line in Coconut source)


else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr', "y": 'Expr', "return": 'Doc'})  #44 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    The parts that differ of two expressions of the same kind, or else both of
    them. (A decoder's type can have a ? for either of two types, and a _ for any.)
    """  #40 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
        if not _coconut_match_check_4:  #46 (line in Coconut source)
            if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Builtin):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == "_"):  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_4 = True  #46 (line in Coconut source)
            if _coconut_match_check_4:  #46 (line in Coconut source)

                return _SAME  #46 (line in Coconut source)

        if not _coconut_match_check_4:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Op):  #47 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #47 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Op, 'Op', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #47 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == "?"):  #47 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[1]  #47 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8[2]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_4 = True  #47 (line in Coconut source)
            if _coconut_match_check_4:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)
                a = _coconut_match_set_name_a  #47 (line in Coconut source)
                b = _coconut_match_set_name_b  #47 (line in Coconut source)
                y = _coconut_match_set_name_y  #47 (line in Coconut source)

                if _SAME in (_diff(a, y), _diff(b, y)):  #47 (line in Coconut source)
                    return _SAME  #47 (line in Coconut source)
                return _coconut_tail_call_of(_both)(prettyExpr(x), prettyExpr(y))  #47 (line in Coconut source)

        if not _coconut_match_check_4:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 2:  #48 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #48 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #48 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9, Record)) and (_coconut.isinstance(_coconut_match_temp_10, Record)):  #48 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Record, 'Record', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Record, 'Record', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #48 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #48 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_12[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_4 = True  #48 (line in Coconut source)
            if _coconut_match_check_4:  #48 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #48 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #48 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("{", ":", "}", xs, ys)  #48 (line in Coconut source)

        if not _coconut_match_check_4:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #49 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, RecordLit)) and (_coconut.isinstance(_coconut_match_temp_14, RecordLit)):  #49 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #49 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_16[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_4 = True  #49 (line in Coconut source)
            if _coconut_match_check_4:  #49 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #49 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #49 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("{", "=", "}", xs, ys)  #49 (line in Coconut source)

        if not _coconut_match_check_4:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #50 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, Union)) and (_coconut.isinstance(_coconut_match_temp_18, Union)):  #50 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Union, 'Union', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Union, 'Union', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #50 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #50 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_20[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_4 = True  #50 (line in Coconut source)
            if _coconut_match_check_4:  #50 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #50 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #50 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("<", ":", ">", xs, ys)  #50 (line in Coconut source)

        if not _coconut_match_check_4:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #51 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, ListLit)) and (_coconut.isinstance(_coconut_match_temp_22, ListLit)):  #51 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #51 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23[1]  #51 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_24[1]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_4 = True  #51 (line in Coconut source)
            if _coconut_match_check_4:  #51 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #51 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #51 (line in Coconut source)
                if len(xs) == len(ys) and xs:  #51 (line in Coconut source)

                    return _coconut_tail_call_of(_around)([_diff(x, y) for x, y in zip(xs, ys)], lambda items: _listed("[", ",", "]", items))  #52 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_4 = False  #51 (line in Coconut source)

        if not _coconut_match_check_4:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #53 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Some)) and (_coconut.isinstance(_coconut_match_temp_26, Some)):  #53 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Some, 'Some', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Some, 'Some', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_4 = True  #53 (line in Coconut source)
            if _coconut_match_check_4:  #53 (line in Coconut source)
                x = _coconut_match_set_name_x  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)

                if TYPE_CHECKING:  #54 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    @_coconut_tco  #54 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #54 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
                        _coconut_match_check_0 = False  #54 (line in Coconut source)
                        if TYPE_CHECKING:  #54 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #54 (line in Coconut source)
                            inner = _coconut_sentinel  #54 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_args[0]  #54 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #54 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_0 = True  #54 (line in Coconut source)
                        if _coconut_match_check_0:  #54 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #54 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Some(x), Some(y)) = _around([_diff(x, y)], def ([inner]) => _cat("Some ", inner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
                        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(Some(x), Some(y)) = _around([_diff(x, y)], def ([inner]) => _cat("Some ", inner))', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)
                        return _coconut_tail_call_of(_cat)("Some ", inner)  #54 (line in Coconut source)

                return _coconut_tail_call_of(_around)([_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #53 (line in Coconut source)

        if not _coconut_match_check_4:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #54 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #54 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, App)) and (_coconut.isinstance(_coconut_match_temp_30, App)):  #54 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, App, 'App', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, App, 'App', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #54 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_31[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[1]  #54 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_32[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_4 = True  #54 (line in Coconut source)
            if _coconut_match_check_4:  #54 (line in Coconut source)
                f = _coconut_match_set_name_f  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                g = _coconut_match_set_name_g  #54 (line in Coconut source)
                y = _coconut_match_set_name_y  #54 (line in Coconut source)
                if f == g:  #54 (line in Coconut source)

                    if TYPE_CHECKING:  #55 (line in Coconut source)
                        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        @_coconut_tco  #55 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
                        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
                            _coconut_match_check_1 = False  #55 (line in Coconut source)
                            if TYPE_CHECKING:  #55 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_sentinel  #55 (line in Coconut source)
                                inner = _coconut_sentinel  #55 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_args[0]  #55 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #55 (line in Coconut source)
                                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                        _coconut_match_check_1 = True  #55 (line in Coconut source)
                            if _coconut_match_check_1:  #55 (line in Coconut source)
                                inner = _coconut_match_set_name_inner  #55 (line in Coconut source)
                            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #55 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(App(f, x), App(g, y) if f == g) = _around([_diff(x, y)], def ([inner]) => _cat(prettyExpr(f), " ", inner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
                            if _coconut_match_check_1 is False:  #55 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(App(f, x), App(g, y) if f == g) = _around([_diff(x, y)], def ([inner]) => _cat(prettyExpr(f), " ", inner))', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
                            return _coconut_tail_call_of(_cat)(prettyExpr(f), " ", inner)  #55 (line in Coconut source)

                    return _coconut_tail_call_of(_around)([_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_4 = False  #54 (line in Coconut source)

        if not _coconut_match_check_4:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #55 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #55 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_33, Pi)) and (_coconut.isinstance(_coconut_match_temp_34, Pi)):  #55 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #55 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_35[1]  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[2]  #55 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_36[1]  #55 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_36[2]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_4 = True  #55 (line in Coconut source)
            if _coconut_match_check_4:  #55 (line in Coconut source)
                a = _coconut_match_set_name_a  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
                b = _coconut_match_set_name_b  #55 (line in Coconut source)
                y = _coconut_match_set_name_y  #55 (line in Coconut source)

                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(align(_cat("  ", domain  #58 (line in Coconut source)
                        , hardline, "→ "  #59 (line in Coconut source)
                        , result))) for  #58 (line in Coconut source)
                        [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
                else:  #58 (line in Coconut source)
                    @_coconut_tco  #58 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                        _coconut_match_check_2 = False  #58 (line in Coconut source)
                        if TYPE_CHECKING:  #58 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_sentinel  #58 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_sentinel  #58 (line in Coconut source)
                            domain = _coconut_sentinel  #58 (line in Coconut source)
                            result = _coconut_sentinel  #58 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_args[0]  #58 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #58 (line in Coconut source)
                                _coconut_match_set_name_domain = _coconut_match_temp_2[0]  #58 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_2[1]  #58 (line in Coconut source)
                                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                    _coconut_match_check_2 = True  #58 (line in Coconut source)
                        if _coconut_match_check_2:  #58 (line in Coconut source)
                            domain = _coconut_match_set_name_domain  #58 (line in Coconut source)
                            result = _coconut_match_set_name_result  #58 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #58 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Pi(_, a, x), Pi(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                        if _coconut_match_check_2 is False:  #58 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(Pi(_, a, x), Pi(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                        return _coconut_tail_call_of(align)(_cat("  ", domain  #58 (line in Coconut source)
                            , hardline, "→ ", result))  #59 (line in Coconut source)

                return _coconut_tail_call_of(_around)([_diff(a, b), _diff(x, y)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #55 (line in Coconut source)
                    "  ", domain, hardline, "→ ", result))) for  #56 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #55 (line in Coconut source)

        if not _coconut_match_check_4:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2:  #58 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #58 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_37, Lam)) and (_coconut.isinstance(_coconut_match_temp_38, Lam)):  #58 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #58 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_39[1]  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[2]  #58 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_40[1]  #58 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_40[2]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_4 = True  #58 (line in Coconut source)
            if _coconut_match_check_4:  #58 (line in Coconut source)
                a = _coconut_match_set_name_a  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)
                b = _coconut_match_set_name_b  #58 (line in Coconut source)
                y = _coconut_match_set_name_y  #58 (line in Coconut source)

                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(align(_cat("λ(… : ", domain, ")", hardline, "→ ", result))) for [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    @_coconut_tco  #61 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #61 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
                        _coconut_match_check_3 = False  #61 (line in Coconut source)
                        if TYPE_CHECKING:  #61 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_sentinel  #61 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_sentinel  #61 (line in Coconut source)
                            domain = _coconut_sentinel  #61 (line in Coconut source)
                            result = _coconut_sentinel  #61 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_args[0]  #61 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #61 (line in Coconut source)
                                _coconut_match_set_name_domain = _coconut_match_temp_3[0]  #61 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_3[1]  #61 (line in Coconut source)
                                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                    _coconut_match_check_3 = True  #61 (line in Coconut source)
                        if _coconut_match_check_3:  #61 (line in Coconut source)
                            domain = _coconut_match_set_name_domain  #61 (line in Coconut source)
                            result = _coconut_match_set_name_result  #61 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #61 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Lam(_, a, x), Lam(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #61 (line in Coconut source)
                        if _coconut_match_check_3 is False:  #61 (line in Coconut source)
                            raise _coconut_FunctionMatchError('case(Lam(_, a, x), Lam(_, b, y)) = _around([_diff(a, b), _diff(x, y)], def ([domain, result]) => align(_cat(', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)
                        return _coconut_tail_call_of(align)(_cat("λ(… : ", domain, ")", hardline, "→ ", result))  #61 (line in Coconut source)

                return _coconut_tail_call_of(_around)([_diff(a, b), _diff(x, y)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #58 (line in Coconut source)
                    "λ(… : ", domain, ")", hardline, "→ ", result))) for  #59 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #58 (line in Coconut source)

        if not _coconut_match_check_4:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #61 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_42  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_4 = True  #61 (line in Coconut source)
            if _coconut_match_check_4:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
                y = _coconut_match_set_name_y  #61 (line in Coconut source)

                return _coconut_tail_call_of(_both)(prettyExpr(x), prettyExpr(y))  #61 (line in Coconut source)



        if _coconut_match_check_4 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside:', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




@_coconut_tco  #64 (line in Coconut source)
def _both(x: Doc, y: Doc) -> Doc:  #64 (line in Coconut source)
    return _coconut_tail_call_of(align)(_cat("- ", align(x), hardline, "+ ", align(y)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _around(inner: _coconut.typing.Sequence[Doc], func: _coconut.typing.Callable[[_coconut.typing.Sequence[Doc]], Doc]) -> Doc:  #67 (line in Coconut source)
    """What goes around some differences, if there are any."""  #68 (line in Coconut source)
    if any((x is not _SAME for x in inner)):  #69 (line in Coconut source)
        return _coconut_tail_call_of(func)(inner)  #69 (line in Coconut source)
    return _SAME  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _fields(start: str, sign: str, end: str, xs: T.Mapping[str, _coconut.typing.Optional[Expr]], ys: T.Mapping[str, _coconut.typing.Optional[Expr]]) -> Doc:  #72 (line in Coconut source)
    _coconut_where_names_0 = sorted({*xs, *ys})  #76 (line in Coconut source)
    _coconut_where_changed_0 = [x for name in _coconut_where_names_0 for x in [_changed(name, sign, xs, ys),] if x is not _SAME]  #77 (line in Coconut source)


    if not _coconut_where_changed_0:  #74 (line in Coconut source)
        return _SAME  #74 (line in Coconut source)
    return _coconut_tail_call_of(_listed)(start, "|" if start == "<" else ",", end, [*_coconut_where_changed_0, *([_SAME,] if len(_coconut_where_changed_0) < len(_coconut_where_names_0) else [])])  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _changed(name: str, sign: str, xs: T.Mapping[str, _coconut.typing.Optional[Expr]], ys: T.Mapping[str, _coconut.typing.Optional[Expr]]) -> Doc:  #80 (line in Coconut source)
    """How a field differs."""  #81 (line in Coconut source)
    if name not in ys:  #82 (line in Coconut source)
        return _coconut_tail_call_of(_cat)("- ", _field(name, sign, xs[name]))  #83 (line in Coconut source)
    if name not in xs:  #84 (line in Coconut source)
        return _coconut_tail_call_of(_cat)("+ ", _field(name, sign, ys[name]))  #85 (line in Coconut source)
    _coconut_case_match_to_0 = (xs[name], ys[name])  #86 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #87 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is None) and (_coconut_case_match_to_0[1] is None):  #87 (line in Coconut source)
        _coconut_case_match_check_0 = True  #87 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #87 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (None, None):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
        return _SAME  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #89 (line in Coconut source)
            x = _coconut_sentinel  #89 (line in Coconut source)
            y = _coconut_sentinel  #89 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #89 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #89 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_0[1]  #89 (line in Coconut source)
            _coconut_case_match_check_0 = True  #89 (line in Coconut source)
        if _coconut_case_match_check_0:  #89 (line in Coconut source)
            x = _coconut_match_set_name_x  #89 (line in Coconut source)
            y = _coconut_match_set_name_y  #89 (line in Coconut source)
        if _coconut_case_match_check_0 and not (x is not None and y is not None):  #89 (line in Coconut source)
            _coconut_case_match_check_0 = False  #89 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #89 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, y) if x is not None and y is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                assert x is not None and y is not None  #89 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyLabel(name), f" {sign} ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                @_coconut_tco  #90 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #90 (line in Coconut source)
                def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
                    _coconut_match_check_5 = False  #90 (line in Coconut source)
                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #90 (line in Coconut source)
                        inner = _coconut_sentinel  #90 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_args[0]  #90 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 1):  #90 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_43[0]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_5 = True  #90 (line in Coconut source)
                    if _coconut_match_check_5:  #90 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #90 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #90 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return _around([_diff(x, y)], def ([inner]) => _cat(prettyLabel(name), f" {sign} ", inner))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)
                    if _coconut_match_check_5 is False:  #90 (line in Coconut source)
                        raise _coconut_FunctionMatchError('return _around([_diff(x, y)], def ([inner]) => _cat(prettyLabel(name), f" {sign} ", inner))', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
                    return _coconut_tail_call_of(_cat)(prettyLabel(name), f" {sign} ", inner)  #90 (line in Coconut source)

            return _coconut_tail_call_of(_around)([_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyLabel(name), f" {sign} ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #91 (line in Coconut source)
            x = _coconut_sentinel  #91 (line in Coconut source)
            y = _coconut_sentinel  #91 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #91 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_0[1]  #91 (line in Coconut source)
            _coconut_case_match_check_0 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_0:  #91 (line in Coconut source)
            x = _coconut_match_set_name_x  #91 (line in Coconut source)
            y = _coconut_match_set_name_y  #91 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, y):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of(_both)(_field(name, sign, x), _field(name, sign, y))  #92 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #86 (line in Coconut source)
                _coconut.match_already_handled()  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #86 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #80 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _field(name: str, sign: str, x: _coconut.typing.Optional[Expr]) -> Doc:  #95 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(prettyLabel(name), *([f" {sign} ", align(prettyExpr(x))] if x is not None else []))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #95 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _listed(start: str, between: str, end: str, items: _coconut.typing.Sequence[Doc]) -> Doc:  #99 (line in Coconut source)
    return _coconut_tail_call_of(align)(_cat(start, " ", _joined(hardline, between, items), hardline, end))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _joined(line: Doc, between: str, items: _coconut.typing.Sequence[Doc]) -> Doc:  #103 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(*(_cat(line, between, " ", item) if i else item for i, item in enumerate(items)))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #103 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "diff",]  #108 (line in Coconut source)
