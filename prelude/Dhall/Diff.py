#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc2726b2

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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
from prelude.Prettyprinter import align  #32 (line in Coconut source)
from prelude.Prettyprinter import _cat  #32 (line in Coconut source)
from prelude.Prettyprinter import defaultLayoutOptions  #32 (line in Coconut source)
from prelude.Prettyprinter import Doc  #32 (line in Coconut source)
from prelude.Prettyprinter import hardline  #32 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  #32 (line in Coconut source)
from prelude.Prettyprinter import renderString  #32 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def diff(expected: Expr, actual: Expr) -> str:  #43 (line in Coconut source)
    """
    diffNormalized :: (Eq a, Pretty a) => Expr s a -> Expr s a -> Doc Ann
    -- the differences of two expressions, which should be in normal form
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((renderString))(  #48 (line in Coconut source)
        (layoutPretty)(defaultLayoutOptions,  #50 (line in Coconut source)
        _diff(denote(expected), denote(actual))))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #43 (line in Coconut source)


_SAME = _cat("…")  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _diff(x: Expr, y: Expr) -> Doc:  #58 (line in Coconut source)
    if alphaNormalize(x) == alphaNormalize(y):  #59 (line in Coconut source)
        return _SAME  #59 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(x, y)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff)  #58 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def _inside(x: Expr, y: Expr) -> Doc:  #63 (line in Coconut source)
        """
    The parts that differ of two expressions of the same kind, or else both of
    them. (A decoder's type can have a ? for either of two types, and a _ for any.)
    """  #63 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Op, 'Op', 3)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(x, Builtin) and _coconut.bool():  #69 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Builtin)(x))[0]  #69 (line in Coconut source)
            assert _coconut_case_item_0 == "_"  #69 (line in Coconut source)
            return _SAME  #69 (line in Coconut source)
        if _coconut.isinstance(x, Op) and _coconut.bool():  #70 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(x))[0]  #70 (line in Coconut source)
            assert _coconut_case_item_1 == "?"  #70 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(x))[1]  #70 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(Op)(x))[2]  #70 (line in Coconut source)
            _coconut_case_x_0 = x  #71 (line in Coconut source)
            return (_SAME  #71 (line in Coconut source)
                if _SAME in (_diff(_coconut_case_a_0, y), _diff(_coconut_case_b_0, y))  #72 (line in Coconut source)
                else _both(prettyExpr(_coconut_case_x_0), prettyExpr(y)))  #73 (line in Coconut source)
        if _coconut.isinstance(x, Record) and _coconut.isinstance(y, Record):  #75 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Record)(x))[0]  #75 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(Record)(y))[0]  #75 (line in Coconut source)
            return _fields("{", ":", "}", _coconut_case_xs_0, _coconut_case_ys_0)  #75 (line in Coconut source)
        if _coconut.isinstance(x, RecordLit) and _coconut.isinstance(y, RecordLit):  #76 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(RecordLit)(x))[0]  #76 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.data_fields_tuple(_coconut.fields_of(RecordLit)(y))[0]  #76 (line in Coconut source)
            return _fields("{", "=", "}", _coconut_case_xs_1, _coconut_case_ys_1)  #76 (line in Coconut source)
        if _coconut.isinstance(x, Union) and _coconut.isinstance(y, Union):  #77 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.data_fields_tuple(_coconut.fields_of(Union)(x))[0]  #77 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.data_fields_tuple(_coconut.fields_of(Union)(y))[0]  #77 (line in Coconut source)
            return _fields("<", ":", ">", _coconut_case_xs_2, _coconut_case_ys_2)  #77 (line in Coconut source)
        if _coconut.isinstance(x, ListLit) and _coconut.isinstance(y, ListLit):  #78 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.data_fields_tuple(_coconut.fields_of(ListLit)(x))[1]  #78 (line in Coconut source)
            _coconut_case_ys_3 = _coconut.data_fields_tuple(_coconut.fields_of(ListLit)(y))[1]  #78 (line in Coconut source)
            if len(_coconut_case_xs_3) == len(_coconut_case_ys_3) and _coconut_case_xs_3:  #78 (line in Coconut source)
                return _around(  #79 (line in Coconut source)
                    [_diff(x, y) for x, y in zip(_coconut_case_xs_3, _coconut_case_ys_3)], lambda items: _listed("[", ",", "]", items))  #80 (line in Coconut source)
        if _coconut.isinstance(x, Some) and _coconut.isinstance(y, Some):  #82 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Some)(x))[0]  #82 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Some)(y))[0]  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
            else:  #82 (line in Coconut source)
                @_coconut_tco  #82 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #82 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
                    if TYPE_CHECKING:  #82 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #82 (line in Coconut source)
                        inner = _coconut_sentinel  #82 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #82 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1)):  #82 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                    if _coconut_match_kwargs:  #82 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #82 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([inner])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
                    return _coconut_tail_call_of(_cat)("Some ", inner)  #83 (line in Coconut source)

            return _around(  #82 (line in Coconut source)
                [_diff(_coconut_case_x_1, _coconut_case_y_0),], ((lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #83 (line in Coconut source)
        if _coconut.isinstance(x, App) and _coconut.isinstance(y, App):  #85 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #85 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(App)(x))[0]  #85 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(App)(y))[0]  #85 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(y))[1]  #85 (line in Coconut source)
            if f == g:  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    @_coconut_tco  #85 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #85 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
                        if TYPE_CHECKING:  #85 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #85 (line in Coconut source)
                            inner = _coconut_sentinel  #85 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #85 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #85 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1)):  #85 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                        if _coconut_match_kwargs:  #85 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #85 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #85 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([inner])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
                        return _coconut_tail_call_of(_cat)(prettyExpr(f), " ", inner)  #86 (line in Coconut source)

                return _around(  #85 (line in Coconut source)
                    [_diff(_coconut_case_x_2, _coconut_case_y_1),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #86 (line in Coconut source)
        if _coconut.isinstance(x, Pi) and _coconut.isinstance(y, Pi):  #89 (line in Coconut source)
            _coconut_case_a_1 = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Pi)(x))[2]  #88 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(Pi)(y))[1]  #88 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Pi)(y))[2]  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(align(_cat(  #91 (line in Coconut source)
                    "  ", domain, hardline, "→ ", result))) for  #92 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #91 (line in Coconut source)
            else:  #88 (line in Coconut source)
                @_coconut_tco  #88 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
                    if TYPE_CHECKING:  #88 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_sentinel  #88 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #88 (line in Coconut source)
                        domain = _coconut_sentinel  #88 (line in Coconut source)
                        result = _coconut_sentinel  #88 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #88 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_2[0]  #88 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_2[1]  #88 (line in Coconut source)
                    if _coconut_match_kwargs:  #88 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #88 (line in Coconut source)
                    result = _coconut_match_set_name_result  #88 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #88 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([domain, result])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
                    return _coconut_tail_call_of(align)(_cat(  #91 (line in Coconut source)
                        "  ", domain, hardline, "→ ", result))  #92 (line in Coconut source)

            return _around([_diff(_coconut_case_a_1, _coconut_case_b_1), _diff(_coconut_case_x_3, _coconut_case_y_2)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #91 (line in Coconut source)
                "  ", domain, hardline, "→ ", result))) for  #92 (line in Coconut source)
                [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #91 (line in Coconut source)
        if _coconut.isinstance(x, Lam) and _coconut.isinstance(y, Lam):  #95 (line in Coconut source)
            _coconut_case_a_2 = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Lam)(x))[2]  #94 (line in Coconut source)
            _coconut_case_b_2 = _coconut.data_fields_tuple(_coconut.fields_of(Lam)(y))[1]  #94 (line in Coconut source)
            _coconut_case_y_3 = _coconut.data_fields_tuple(_coconut.fields_of(Lam)(y))[2]  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(align(_cat(  #97 (line in Coconut source)
                    "λ(… : ", domain, ")", hardline, "→ ", result))) for  #98 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
            else:  #94 (line in Coconut source)
                @_coconut_tco  #94 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
                    if TYPE_CHECKING:  #94 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_sentinel  #94 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_sentinel  #94 (line in Coconut source)
                        domain = _coconut_sentinel  #94 (line in Coconut source)
                        result = _coconut_sentinel  #94 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #94 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #94 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_3[1]  #94 (line in Coconut source)
                    if _coconut_match_kwargs:  #94 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #94 (line in Coconut source)
                    result = _coconut_match_set_name_result  #94 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([domain, result])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
                    return _coconut_tail_call_of(align)(_cat(  #97 (line in Coconut source)
                        "λ(… : ", domain, ")", hardline, "→ ", result))  #98 (line in Coconut source)

            return _around([_diff(_coconut_case_a_2, _coconut_case_b_2), _diff(_coconut_case_x_4, _coconut_case_y_3)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #97 (line in Coconut source)
                "λ(… : ", domain, ")", hardline, "→ ", result))) for  #98 (line in Coconut source)
                [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #97 (line in Coconut source)
        _coconut_case_x_5 = _coconut_case_y_4 = _coconut_sentinel  #100 (line in Coconut source)
        return _both(prettyExpr(_coconut_case_x_5), prettyExpr(_coconut_case_y_4))  #100 (line in Coconut source)


else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr', "y": 'Expr', "return": 'Doc'})  #63 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    The parts that differ of two expressions of the same kind, or else both of
    them. (A decoder's type can have a ? for either of two types, and a _ for any.)
    """  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 2:  #69 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Builtin):  #69 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == "_"):  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)

                return _SAME  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Op):  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #70 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Op, 'Op', 3)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_7  #70 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == "?"):  #70 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[1]  #70 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8[2]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)
                a = _coconut_match_set_name_a  #70 (line in Coconut source)
                b = _coconut_match_set_name_b  #70 (line in Coconut source)
                y = _coconut_match_set_name_y  #70 (line in Coconut source)

                if _SAME in (_diff(a, y), _diff(b, y)):  #72 (line in Coconut source)
                    return _SAME  #72 (line in Coconut source)
                return _coconut_tail_call_of(_both)(prettyExpr(x), prettyExpr(y))  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2:  #75 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #75 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_9, Record)) and (_coconut.isinstance(_coconut_match_temp_10, Record)):  #75 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Record, 'Record', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Record, 'Record', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #75 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_12[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #75 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #75 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("{", ":", "}", xs, ys)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #76 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_13, RecordLit)) and (_coconut.isinstance(_coconut_match_temp_14, RecordLit)):  #76 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #76 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_15[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_16[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #76 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #76 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("{", "=", "}", xs, ys)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #77 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, Union)) and (_coconut.isinstance(_coconut_match_temp_18, Union)):  #77 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Union, 'Union', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Union, 'Union', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #77 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_19[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_20[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #77 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #77 (line in Coconut source)

                return _coconut_tail_call_of(_fields)("<", ":", ">", xs, ys)  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #78 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #78 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, ListLit)) and (_coconut.isinstance(_coconut_match_temp_22, ListLit)):  #78 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #78 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_23[1]  #78 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_24[1]  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #78 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #78 (line in Coconut source)
                if len(xs) == len(ys) and xs:  #78 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #79 (line in Coconut source)
                        [_diff(x, y) for x, y in zip(xs, ys)], lambda items: _listed("[", ",", "]", items))  #80 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_0 = False  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 2:  #82 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #82 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Some)) and (_coconut.isinstance(_coconut_match_temp_26, Some)):  #82 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Some, 'Some', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, Some, 'Some', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_28[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                y = _coconut_match_set_name_y  #82 (line in Coconut source)

                if TYPE_CHECKING:  #82 (line in Coconut source)
                    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    @_coconut_tco  #82 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #82 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
                        if TYPE_CHECKING:  #82 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_sentinel  #82 (line in Coconut source)
                            inner = _coconut_sentinel  #82 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #82 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1)):  #82 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                        if _coconut_match_kwargs:  #82 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
                        inner = _coconut_match_set_name_inner  #82 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([inner])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
                        return _coconut_tail_call_of(_cat)("Some ", inner)  #83 (line in Coconut source)

                return _coconut_tail_call_of(_around)(  #82 (line in Coconut source)
                    [_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat("Some ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #85 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_29, App)) and (_coconut.isinstance(_coconut_match_temp_30, App)):  #85 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, App, 'App', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, App, 'App', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #85 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_31[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[1]  #85 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_32[0]  #85 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[1]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                f = _coconut_match_set_name_f  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                g = _coconut_match_set_name_g  #85 (line in Coconut source)
                y = _coconut_match_set_name_y  #85 (line in Coconut source)
                if f == g:  #85 (line in Coconut source)

                    if TYPE_CHECKING:  #85 (line in Coconut source)
                        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #86 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        @_coconut_tco  #85 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #85 (line in Coconut source)
                        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
                            if TYPE_CHECKING:  #85 (line in Coconut source)
                                _coconut_match_set_name_inner = _coconut_sentinel  #85 (line in Coconut source)
                                inner = _coconut_sentinel  #85 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #85 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_args[0]  #85 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1)):  #85 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                            if _coconut_match_kwargs:  #85 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
                            inner = _coconut_match_set_name_inner  #85 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #85 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([inner])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
                            return _coconut_tail_call_of(_cat)(prettyExpr(f), " ", inner)  #86 (line in Coconut source)

                    return _coconut_tail_call_of(_around)(  #85 (line in Coconut source)
                        [_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyExpr(f), " ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #86 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_0 = False  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #88 (line in Coconut source)
                if (  #88 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_33, Pi)) and (_coconut.isinstance(_coconut_match_temp_34, Pi)):  #89 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Pi, 'Pi', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #88 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_35[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[2]  #88 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_36[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_36[2]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                a = _coconut_match_set_name_a  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                b = _coconut_match_set_name_b  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(align(_cat(  #91 (line in Coconut source)
                        "  ", domain, hardline, "→ ", result))) for  #92 (line in Coconut source)
                        [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #91 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    @_coconut_tco  #88 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #88 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
                        if TYPE_CHECKING:  #88 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_sentinel  #88 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_sentinel  #88 (line in Coconut source)
                            domain = _coconut_sentinel  #88 (line in Coconut source)
                            result = _coconut_sentinel  #88 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #88 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #88 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #88 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_match_temp_2[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_2[1]  #88 (line in Coconut source)
                        if _coconut_match_kwargs:  #88 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)
                        domain = _coconut_match_set_name_domain  #88 (line in Coconut source)
                        result = _coconut_match_set_name_result  #88 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #88 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([domain, result])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
                        return _coconut_tail_call_of(align)(_cat(  #91 (line in Coconut source)
                            "  ", domain, hardline, "→ ", result))  #92 (line in Coconut source)

                return _coconut_tail_call_of(_around)([_diff(a, b), _diff(x, y)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #91 (line in Coconut source)
                    "  ", domain, hardline, "→ ", result))) for  #92 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #94 (line in Coconut source)
                if (  #94 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_37, Lam)) and (_coconut.isinstance(_coconut_match_temp_38, Lam)):  #95 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #94 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_39[1]  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[2]  #94 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_40[1]  #94 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_40[2]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                a = _coconut_match_set_name_a  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                b = _coconut_match_set_name_b  #94 (line in Coconut source)
                y = _coconut_match_set_name_y  #94 (line in Coconut source)

                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(align(_cat(  #97 (line in Coconut source)
                        "λ(… : ", domain, ")", hardline, "→ ", result))) for  #98 (line in Coconut source)
                        [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #97 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    @_coconut_tco  #94 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #94 (line in Coconut source)
                    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
                        if TYPE_CHECKING:  #94 (line in Coconut source)
                            _coconut_match_set_name_domain = _coconut_sentinel  #94 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_sentinel  #94 (line in Coconut source)
                            domain = _coconut_sentinel  #94 (line in Coconut source)
                            result = _coconut_sentinel  #94 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #94 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #94 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #94 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                        _coconut_match_set_name_domain = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_3[1]  #94 (line in Coconut source)
                        if _coconut_match_kwargs:  #94 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ([domain, result])', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)
                        domain = _coconut_match_set_name_domain  #94 (line in Coconut source)
                        result = _coconut_match_set_name_result  #94 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #94 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([domain, result])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
                        return _coconut_tail_call_of(align)(_cat(  #97 (line in Coconut source)
                            "λ(… : ", domain, ")", hardline, "→ ", result))  #98 (line in Coconut source)

                return _coconut_tail_call_of(_around)([_diff(a, b), _diff(x, y)], ((lambda _coconut_lambda_arg_0: ([(align(_cat(  #97 (line in Coconut source)
                    "λ(… : ", domain, ")", hardline, "→ ", result))) for  #98 (line in Coconut source)
                    [domain, result] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3))  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #100 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_42  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                y = _coconut_match_set_name_y  #100 (line in Coconut source)

                return _coconut_tail_call_of(_both)(prettyExpr(x), prettyExpr(y))  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




@_coconut_tco  #103 (line in Coconut source)
def _both(x: Doc, y: Doc) -> Doc:  #103 (line in Coconut source)
    return _coconut_tail_call_of(align)(_cat("- ", align(x), hardline, "+ ", align(y)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #103 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _around(inner: _coconut.typing.Sequence[Doc], func: _coconut.typing.Callable[[_coconut.typing.Sequence[Doc]], Doc]) -> Doc:  #106 (line in Coconut source)
    """What goes around some differences, if there are any."""  #107 (line in Coconut source)
    if any((x is not _SAME for x in inner)):  #108 (line in Coconut source)
        return _coconut_tail_call_of(func)(inner)  #108 (line in Coconut source)
    return _SAME  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #106 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _fields(  #111 (line in Coconut source)
    start: str,  #112 (line in Coconut source)
    sign: str,  #113 (line in Coconut source)
    end: str,  #114 (line in Coconut source)
    xs: T.Mapping[str, _coconut.typing.Optional[Expr]],  #115 (line in Coconut source)
    ys: T.Mapping[str, _coconut.typing.Optional[Expr]]  #116 (line in Coconut source)
    ) -> Doc:  #117 (line in Coconut source)
    _coconut_where_names_0 = sorted({*xs, *ys})  #126 (line in Coconut source)
    _coconut_where_changed_0 = [  #127 (line in Coconut source)
        x for name in _coconut_where_names_0 for x in [_changed(name, sign, xs, ys),] if x is not _SAME]  #128 (line in Coconut source)


    if not _coconut_where_changed_0:  #119 (line in Coconut source)
        return _SAME  #119 (line in Coconut source)
    return _coconut_tail_call_of(_listed)(  #119 (line in Coconut source)
            start,  #120 (line in Coconut source)
            "|" if start == "<" else ",",  #121 (line in Coconut source)
            end,  #122 (line in Coconut source)
            [*_coconut_where_changed_0, *([_SAME,] if len(_coconut_where_changed_0) < len(_coconut_where_names_0) else [])])  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #111 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _changed(  #132 (line in Coconut source)
    name: str,  #133 (line in Coconut source)
    sign: str,  #134 (line in Coconut source)
    xs: T.Mapping[str, _coconut.typing.Optional[Expr]],  #135 (line in Coconut source)
    ys: T.Mapping[str, _coconut.typing.Optional[Expr]]  #136 (line in Coconut source)
    ) -> Doc:  #137 (line in Coconut source)
    """How a field differs."""  #138 (line in Coconut source)
    if name not in ys:  #139 (line in Coconut source)
        return _coconut_tail_call_of(_cat)("- ", _field(name, sign, xs[name]))  #140 (line in Coconut source)
    if name not in xs:  #141 (line in Coconut source)
        return _coconut_tail_call_of(_cat)("+ ", _field(name, sign, ys[name]))  #142 (line in Coconut source)
    _coconut_case_match_to_0 = (xs[name], ys[name])  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is None) and (_coconut_case_match_to_0[1] is None):  #144 (line in Coconut source)
        _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #144 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (None, None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return _SAME  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #146 (line in Coconut source)
            x = _coconut_sentinel  #146 (line in Coconut source)
            y = _coconut_sentinel  #146 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #146 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #146 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_0[1]  #146 (line in Coconut source)
            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0:  #146 (line in Coconut source)
            x = _coconut_match_set_name_x  #146 (line in Coconut source)
            y = _coconut_match_set_name_y  #146 (line in Coconut source)
        if _coconut_case_match_check_0 and not (x is not None and y is not None):  #146 (line in Coconut source)
            _coconut_case_match_check_0 = False  #146 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #146 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                assert x is not None and y is not None  #146 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_cat(prettyLabel(name), f" {sign} ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                @_coconut_tco  #147 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #147 (line in Coconut source)
                def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
                    if TYPE_CHECKING:  #147 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_sentinel  #147 (line in Coconut source)
                        inner = _coconut_sentinel  #147 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #147 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #147 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 1)):  #147 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_43[0]  #147 (line in Coconut source)
                    if _coconut_match_kwargs:  #147 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ([inner])', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #147 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #147 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ([inner])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
                    return _coconut_tail_call_of(_cat)(prettyLabel(name), f" {sign} ", inner)  #147 (line in Coconut source)

            return _coconut_tail_call_of(_around)([_diff(x, y),], ((lambda _coconut_lambda_arg_0: ([(_cat(prettyLabel(name), f" {sign} ", inner)) for [inner] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #148 (line in Coconut source)
            x = _coconut_sentinel  #148 (line in Coconut source)
            y = _coconut_sentinel  #148 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #148 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #148 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_case_match_to_0[1]  #148 (line in Coconut source)
            _coconut_case_match_check_0 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_0:  #148 (line in Coconut source)
            x = _coconut_match_set_name_x  #148 (line in Coconut source)
            y = _coconut_match_set_name_y  #148 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #148 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
            return _coconut_tail_call_of(_both)(_field(name, sign, x), _field(name, sign, y))  #149 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #143 (line in Coconut source)
                _coconut.match_already_handled()  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #143 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #132 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _field(name: str, sign: str, x: _coconut.typing.Optional[Expr]) -> Doc:  #152 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(  #153 (line in Coconut source)
        prettyLabel(name),  #154 (line in Coconut source)
        *([f" {sign} ", align(prettyExpr(x))] if x is not None else []))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _listed(start: str, between: str, end: str, items: _coconut.typing.Sequence[Doc]) -> Doc:  #159 (line in Coconut source)
    return _coconut_tail_call_of(align)(_cat(start, " ", _joined(hardline, between, items), hardline, end))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #159 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _joined(line: Doc, between: str, items: _coconut.typing.Sequence[Doc]) -> Doc:  #163 (line in Coconut source)
    return _coconut_tail_call_of(_cat)(  #164 (line in Coconut source)
        *(_cat(line, between, " ", item) if i else item for i, item in enumerate(items)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #163 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "diff",]  #170 (line in Coconut source)
