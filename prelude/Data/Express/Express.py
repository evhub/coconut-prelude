#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5fdea162

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Express/Express.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Express: expressions for values, in terms of their constructors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #11 (line in Coconut source)
from prelude.Data.Express.Core import val  #11 (line in Coconut source)
from prelude.Data.Express.Core import Value  #11 (line in Coconut source)
from prelude.Data.Express.Core import value  #11 (line in Coconut source)
from prelude.Data.Express.Fold import foldApp  #12 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #13 (line in Coconut source)
from prelude.Data.Express.Utils import mkFunTy  #13 (line in Coconut source)
from prelude.Data.Express.Utils import typeFromRep  #13 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #14 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #14 (line in Coconut source)
from prelude.Data.Typeable import typeRep  #14 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #15 (line in Coconut source)
from prelude.util import field_types  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def expr(x: T.Any, tp: T.Any=None) -> Expr:  #19 (line in Coconut source)
    """
    expr :: Express a => a -> Expr
    -- a value as its constructors' expression: 1:2:[] for [1, 2]. A type of
    --  its own can define __expr__; otherwise, its fields are found. (A list
    --  that might be empty needs its type.)
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(_expr)(x, typeOf(x) if tp is None else asTypeRep(tp))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expr)  #19 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def _expr(x: T.Any, t: TypeRep) -> Expr:  #29 (line in Coconut source)

        _coconut_case_x_0 = x  #31 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__expr__"):  #31 (line in Coconut source)
            return method(_coconut_case_x_0, "__expr__")()  #31 (line in Coconut source)
        _coconut_case_item_0 = x  #32 (line in Coconut source)
        if _coconut.bool():  #32 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #32 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #32 (line in Coconut source)
            if t.tycon is str and _coconut_case_x_1:  #32 (line in Coconut source)
                return reduce(  #33 (line in Coconut source)
                    lambda rest, c: _cons(typeRep(Char), t)(value(_show_char(c), c, Char), rest),  #34 (line in Coconut source)
                    reversed(_coconut_case_x_1),  #35 (line in Coconut source)
                    val(""))  #36 (line in Coconut source)
        if _coconut.isinstance(x, list):  #38 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #38 (line in Coconut source)
            return reduce(  #39 (line in Coconut source)
                lambda rest, y: _cons(t.args[0], t)(_expr(y, t.args[0]), rest),  #40 (line in Coconut source)
                reversed(_coconut_case_x_2),  #41 (line in Coconut source)
                Value("[]", t, _coconut_case_x_2[:0]))  #42 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #44 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #45 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #44 (line in Coconut source)
            return (_constructor("%", _Fraction, [typeRep(int),] * 2, t)(  #45 (line in Coconut source)
                    val(_coconut_case_x_3.numerator), val(_coconut_case_x_3.denominator)))  #46 (line in Coconut source)
        _coconut_case_item_1 = x  #49 (line in Coconut source)
        if _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_case_x_4:  #50 (line in Coconut source)
                return (foldApp([  #50 (line in Coconut source)
                            _constructor("," * (len(_coconut_case_x_4) - 1), lambda *xs: xs, [*t.args,], t),  #52 (line in Coconut source)
                            *(_expr(y, arg) for y, arg in zip(_coconut_case_x_4, t.args))]))  #53 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #57 (line in Coconut source)
        if getattr(_coconut_case_x_5, "_fields", ()) and not callable(_coconut_case_x_5):  #57 (line in Coconut source)
            _coconut_where_types_0 = _types_of_fields(_coconut_case_x_5, t)  #65 (line in Coconut source)
            return (foldApp([  #58 (line in Coconut source)
                        _constructor(type(_coconut_case_x_5).__name__, type(_coconut_case_x_5), _coconut_where_types_0, t),  #60 (line in Coconut source)
                        *(_expr(y, arg) for y, arg in zip(_coconut_case_x_5._asdict().values(), _coconut_where_types_0))]))  #61 (line in Coconut source)

        _coconut_case_x_6 = _coconut_sentinel  #66 (line in Coconut source)
        return val(_coconut_case_x_6, T.cast(T.Any, t))  #66 (line in Coconut source)


else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('0 x, t', {"x": 'T.Any', "t": 'TypeRep', "return": 'Expr'})  #29 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                if (defines)(x, "__expr__"):  #31 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__expr__"))()  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #32 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #32 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
                t = _coconut_match_set_name_t  #32 (line in Coconut source)
                if t.tycon is str and x:  #32 (line in Coconut source)

                    return reduce(  #33 (line in Coconut source)
                        lambda rest, c: _cons(typeRep(Char), t)(value(_show_char(c), c, Char), rest),  #34 (line in Coconut source)
                        reversed(x),  #35 (line in Coconut source)
                        val(""))  #36 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut_match_check_0 = False  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #38 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #38 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, list):  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #38 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_3  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                x = _coconut_match_set_name_x  #38 (line in Coconut source)
                t = _coconut_match_set_name_t  #38 (line in Coconut source)

                return reduce(  #39 (line in Coconut source)
                    lambda rest, y: _cons(t.args[0], t)(_expr(y, t.args[0]), rest),  #40 (line in Coconut source)
                    reversed(x),  #41 (line in Coconut source)
                    Value("[]", t, x[:0]))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #44 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, _Fraction):  #44 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #44 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                t = _coconut_match_set_name_t  #44 (line in Coconut source)

                return _coconut_tail_call_of(_constructor("%", _Fraction, [typeRep(int),] * 2, t))(  #45 (line in Coconut source)
                        val(x.numerator), val(x.denominator))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #49 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_6):  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #49 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_7  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)
                t = _coconut_match_set_name_t  #49 (line in Coconut source)
                if x:  #49 (line in Coconut source)

                    return _coconut_tail_call_of(foldApp)([  #50 (line in Coconut source)
                                _constructor("," * (len(x) - 1), lambda *xs: xs, [*t.args,], t),  #52 (line in Coconut source)
                                *(_expr(y, arg) for y, arg in zip(x, t.args))])  #53 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #57 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_9  #57 (line in Coconut source)
                if not _coconut_match_kwargs:  #57 (line in Coconut source)
                    _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
                t = _coconut_match_set_name_t  #57 (line in Coconut source)
                if getattr(x, "_fields", ()) and not callable(x):  #57 (line in Coconut source)

                    _coconut_where_types_0 = _types_of_fields(x, t)  #65 (line in Coconut source)
                    return _coconut_tail_call_of(foldApp)([  #58 (line in Coconut source)
                                _constructor(type(x).__name__, type(x), _coconut_where_types_0, t),  #60 (line in Coconut source)
                                *(_expr(y, arg) for y, arg in zip(x._asdict().values(), _coconut_where_types_0))])  #61 (line in Coconut source)

                else:  #57 (line in Coconut source)
                    _coconut_match_check_0 = False  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #66 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_11  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)
                t = _coconut_match_set_name_t  #66 (line in Coconut source)

                return _coconut_tail_call_of(val)(x, T.cast(T.Any, t))  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expr', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




def _show_char(c: str) -> str:  #69 (line in Coconut source)
    """A letter as Haskell's Char shows it."""  #70 (line in Coconut source)
    return "'\\''" if c == "'" else "'\"'" if c == '"' else f"'{show(c)[1:-1]}'"  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_char)  #69 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _cons(elem: TypeRep, t: TypeRep) -> Expr:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_constructor)(  #75 (line in Coconut source)
            ":",  #76 (line in Coconut source)
            lambda x, xs: x + xs if (_coconut.isinstance)(xs, str) else [x, *xs],  #77 (line in Coconut source)
            [elem, t],  #78 (line in Coconut source)
            t)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #74 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _constructor(name: str, func: T.Any, args: _coconut.typing.Sequence[TypeRep], result: TypeRep) -> Expr:  #84 (line in Coconut source)
    return _coconut_tail_call_of(Value)(  #85 (line in Coconut source)
        name,  #86 (line in Coconut source)
        reduce(lambda t, arg: (mkFunTy)(arg, t), reversed(args), result),  #87 (line in Coconut source)
        func,  #88 (line in Coconut source)
        len(args))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #84 (line in Coconut source)


def _types_of_fields(x: T.Any, t: TypeRep) -> _coconut.typing.Sequence[TypeRep]:  #93 (line in Coconut source)
    """The types of a value's fields, from their annotations or else from what's in them."""  #94 (line in Coconut source)
    return [  #95 (line in Coconut source)
        typeOf(field) if (isinstance)(found, T.TypeVar) or found is T.Any else typeRep(  #96 (line in Coconut source)
            found)  #97 (line in Coconut source)
        for field, found in zip(  #99 (line in Coconut source)
            x._asdict().values(),  #100 (line in Coconut source)
            field_types(type(x), tuple(map(typeFromRep, t.args)), t.tycon).values())]  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #93 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "expr",]  #107 (line in Coconut source)
