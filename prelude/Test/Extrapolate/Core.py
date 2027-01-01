#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa288828b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/Extrapolate/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Extrapolate.Core: what expressions say about a counterexample: which
parts of it don't matter, and what has to be true of those that do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import not_  #9 (line in Coconut source)
from prelude.base.types import Ordering  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Data.Express import App  #10 (line in Coconut source)
from prelude.Data.Express import canonicalize  #10 (line in Coconut source)
from prelude.Data.Express import canonicalizationWith  #10 (line in Coconut source)
from prelude.Data.Express import exprKey  #10 (line in Coconut source)
from prelude.Data.Express import Expr  #10 (line in Coconut source)
from prelude.Data.Express import expr  #10 (line in Coconut source)
from prelude.Data.Express import fastCanonicalVariations  #10 (line in Coconut source)
from prelude.Data.Express import fold  #10 (line in Coconut source)
from prelude.Data.Express import hasVar  #10 (line in Coconut source)
from prelude.Data.Express import holeAsTypeOf  #10 (line in Coconut source)
from prelude.Data.Express import isHole  #10 (line in Coconut source)
from prelude.Data.Express import isInstanceOf  #10 (line in Coconut source)
from prelude.Data.Express import lookupNames  #10 (line in Coconut source)
from prelude.Data.Express import reifyEq  #10 (line in Coconut source)
from prelude.Data.Express import reifyEqOrd  #10 (line in Coconut source)
from prelude.Data.Express import reifyName  #10 (line in Coconut source)
from prelude.Data.Express import substituteValues  #10 (line in Coconut source)
from prelude.Data.Express import typ  #10 (line in Coconut source)
from prelude.Data.Express import undefinedVar  #10 (line in Coconut source)
from prelude.Data.Express import val  #10 (line in Coconut source)
from prelude.Data.Express import Value  #10 (line in Coconut source)
from prelude.Data.Express import value  #10 (line in Coconut source)
from prelude.Data.Express import vars  #10 (line in Coconut source)
from prelude.Data.Express.Instances import Instances  #35 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #36 (line in Coconut source)
from prelude.Data.Express.Utils import boolTy  #36 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #36 (line in Coconut source)
from prelude.Data.Express.Utils import typeFromRep  #36 (line in Coconut source)
from prelude.Data.Express.Utils import typesIn  #36 (line in Coconut source)
from prelude.Data.Typeable import mkFunTy  #37 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #37 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _arguments_of  #38 (line in Coconut source)
from prelude.Test.LeanCheck.Core import _tested  #38 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #38 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #38 (line in Coconut source)
from prelude.Test.Speculate.Engine import classesFromSchemasAndVariables  #39 (line in Coconut source)
from prelude.Test.Speculate.Engine import theoryAndRepresentativesFromAtoms  #39 (line in Coconut source)
from prelude.Test.Speculate.Reason import Thy  #43 (line in Coconut source)
from prelude.Test.Speculate.Testing import isAssignment  #44 (line in Coconut source)
from prelude.Test.Speculate.Testing import Testing  #44 (line in Coconut source)
from prelude.util import _union_variants  #45 (line in Coconut source)
from prelude.util import field_types  #45 (line in Coconut source)


# What's known about types:


@_coconut_tco  #51 (line in Coconut source)
def background(tp: T.Any) -> _coconut.typing.Sequence[Expr]:  #51 (line in Coconut source)
    """
    background :: Generalizable a => a -> [Expr]
    -- the functions about a type that conditions can be made of: ==, /=, <=,
    --  and <, with length and elem for lists, and the like. A type of its own
    --  says more in a static method, __background__, which gets its arguments
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_background)(asTypeRep(tp))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(background)  #51 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _background(t: TypeRep) -> _coconut.typing.Sequence[Expr]:  #61 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if (defines)(t.tycon, "__background__"):  #63 (line in Coconut source)
            return method(t.tycon, "__background__")(*map(typeFromRep, t.args))  #64 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #65 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #65 (line in Coconut source)
            _coconut_case_t_0 = t  #65 (line in Coconut source)
            _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #66 (line in Coconut source)
            return [*reifyEq(typeFromRep(_coconut_case_t_0)), value("not", not_, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_0])]  #66 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #67 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #67 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #67 (line in Coconut source)
            elem = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
            _coconut_case_t_1 = t  #68 (line in Coconut source)
            return [*_compared(_coconut_case_t_1),  #68 (line in Coconut source)
                Value("length", mkFunTy(_coconut_case_t_1, asTypeRep(int)), len), *(  #69 (line in Coconut source)
                    [Value("elem", mkFunTy(elem, mkFunTy(_coconut_case_t_1, boolTy)), lambda x, xs: x in xs, 2),]  #71 (line in Coconut source)
                    if _has("==", elem) else [])]  #72 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #75 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #75 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #75 (line in Coconut source)
            _coconut_case_t_2 = t  #75 (line in Coconut source)
            return _compared(_coconut_case_t_2) if 2 <= len(args) <= 4 else []  #75 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #76 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #76 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #76 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #76 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #76 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
            _coconut_case_t_3 = t  #77 (line in Coconut source)
            return [*_compared(_coconut_case_t_3),  #77 (line in Coconut source)
                Value("Just", mkFunTy(_coconut_case_x_0, _coconut_case_t_3), Just)]  #78 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #80 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #80 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #80 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            y = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            _coconut_case_t_4 = t  #81 (line in Coconut source)
            return [*_compared(_coconut_case_t_4),  #81 (line in Coconut source)
                Value("Left", mkFunTy(_coconut_case_x_1, _coconut_case_t_4), Left),  #82 (line in Coconut source)
                Value("Right", mkFunTy(y, _coconut_case_t_4), Right)]  #83 (line in Coconut source)
        if isFunTy(t):  #85 (line in Coconut source)
            return []  #85 (line in Coconut source)
        _coconut_case_t_5 = _coconut_sentinel  #86 (line in Coconut source)
        return _compared(_coconut_case_t_5)  #86 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'TypeRep', "return": '_coconut.typing.Sequence[Expr]'})  #61 (line in Coconut source)
    def _background(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #63 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_0  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                t = _coconut_match_set_name_t  #63 (line in Coconut source)
                if (defines)(t.tycon, "__background__"):  #63 (line in Coconut source)

                    return _coconut_tail_call_of(method(t.tycon, "__background__"))(*map(typeFromRep, t.args))  #64 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #65 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1  #65 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == bool):  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #65 (line in Coconut source)
                        _coconut_match_check_0 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, TypeRep, 'TypeRep', 2, ())  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                t = _coconut_match_set_name_t  #65 (line in Coconut source)

                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #66 (line in Coconut source)
                return [*reifyEq(typeFromRep(t)), value("not", not_, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_0])]  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #67 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_3  #67 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if (_coconut_match_temp_4 is not None) and (_coconut_match_temp_4[0] == list):  #67 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[1]  #67 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #67 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_5[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, TypeRep, 'TypeRep', 2, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                t = _coconut_match_set_name_t  #67 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #67 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #67 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(==list, (elem,)) as t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

                return [*_compared(t),  #68 (line in Coconut source)
                    Value("length", mkFunTy(t, asTypeRep(int)), len), *(  #69 (line in Coconut source)
                        [Value("elem", mkFunTy(elem, mkFunTy(t, boolTy)), lambda x, xs: x in xs, 2),]  #71 (line in Coconut source)
                        if _has("==", elem) else [])]  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #75 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_6  #75 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == tuple):  #75 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_7[1]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, TypeRep, 'TypeRep', 2, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                t = _coconut_match_set_name_t  #75 (line in Coconut source)
                args = _coconut_match_set_name_args  #75 (line in Coconut source)

                if 2 <= len(args) <= 4:  #75 (line in Coconut source)
                    return _coconut_tail_call_of(_compared)(t)  #75 (line in Coconut source)
                return []  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #76 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_8  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[0] == Maybe):  #76 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[1]  #76 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 1):  #76 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, TypeRep, 'TypeRep', 2, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                t = _coconut_match_set_name_t  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #76 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(==Maybe, (x,)) as t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

                return [*_compared(t),  #77 (line in Coconut source)
                    Value("Just", mkFunTy(x, t), Just)]  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #80 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_11  #80 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == Either):  #80 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[1]  #80 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #80 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[0]  #80 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_13[1]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, TypeRep, 'TypeRep', 2, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                t = _coconut_match_set_name_t  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                y = _coconut_match_set_name_y  #80 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(==Either, (x, y)) as t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                return [*_compared(t),  #81 (line in Coconut source)
                    Value("Left", mkFunTy(x, t), Left),  #82 (line in Coconut source)
                    Value("Right", mkFunTy(y, t), Right)]  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #85 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_14  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                t = _coconut_match_set_name_t  #85 (line in Coconut source)
                if isFunTy(t):  #85 (line in Coconut source)

                    return []  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_0 = False  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #86 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_15  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                t = _coconut_match_set_name_t  #86 (line in Coconut source)

                return _coconut_tail_call_of(_compared)(t)  #86 (line in Coconut source)



        if not _coconut_match_check_0:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _background', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #61 (line in Coconut source)




def _compared(t: TypeRep) -> _coconut.typing.Sequence[Expr]:  #89 (line in Coconut source)
    """How a type's values are compared, if those in them can be."""  #90 (line in Coconut source)
    return [  #91 (line in Coconut source)
        e for e in reifyEqOrd(typeFromRep(t))  #92 (line in Coconut source)
        if t.tycon not in (list, tuple, Maybe, Either)  #93 (line in Coconut source)
        or all((_has("==" if e.head.name == "/=" else e.head.name, x) for x in t.args))]  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compared)  #89 (line in Coconut source)


def _has(op: str, t: TypeRep) -> bool:  #98 (line in Coconut source)
    return any((e.head.name == op for e in _background(t)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has)  #98 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    def _types_inside(t: TypeRep) -> _coconut.typing.Sequence[TypeRep]:  #102 (line in Coconut source)
        """The types of what a type's constructors hold."""  #102 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_item_8 = t  #105 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_8, TypeRep) or _coconut.isinstance(_coconut_case_item_8, TypeRep) or _coconut.isinstance(_coconut_case_item_8, TypeRep))  #105 (line in Coconut source)
            return []  #105 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #106 (line in Coconut source)
            tycon = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #106 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #106 (line in Coconut source)
            _coconut_where_types_0 = [  #110 (line in Coconut source)
                tp  #111 (line in Coconut source)
                for cls in _union_variants(tycon) or (  #112 (line in Coconut source)
                    [tycon,] if (hasattr)(tycon, "_fields") else [])  #113 (line in Coconut source)
                for tp in field_types(cls, tuple(map(typeFromRep, args)), tycon).values()]  #115 (line in Coconut source)


            return (args if tycon in (list, tuple, Maybe, Either)  #107 (line in Coconut source)
                else [*map(asTypeRep, _coconut_where_types_0),])  #108 (line in Coconut source)

        raise _coconut.NotImplementedError  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'TypeRep', "return": '_coconut.typing.Sequence[TypeRep]'})  #102 (line in Coconut source)
    def _types_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """The types of what a type's constructors hold."""  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_sentinel  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                _coconut_match_check_1 = False  #105 (line in Coconut source)
                if not _coconut_match_check_1:  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep)):  #105 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_17, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == int):  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)

                if not _coconut_match_check_1:  #105 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17  #105 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_18 or _coconut.isinstance(_coconut_match_temp_18, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #105 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[0] == str):  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)

                if not _coconut_match_check_1:  #105 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_17  #105 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_20 or _coconut.isinstance(_coconut_match_temp_20, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #105 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #105 (line in Coconut source)
                        if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_21[0] == Ordering):  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)

            if _coconut_match_check_1:  #105 (line in Coconut source)

                return []  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #106 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #106 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_tycon = _coconut_match_temp_23[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_23[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #106 (line in Coconut source)
                        _coconut_match_check_1 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, TypeRep, 'TypeRep', 2, ())  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                tycon = _coconut_match_set_name_tycon  #106 (line in Coconut source)
                args = _coconut_match_set_name_args  #106 (line in Coconut source)

                _coconut_where_types_0 = [tp  #111 (line in Coconut source)
                    for cls in _union_variants(tycon) or (  #112 (line in Coconut source)
                        [tycon,] if (hasattr)(tycon, "_fields") else [])  #113 (line in Coconut source)
                    for tp in field_types(cls, tuple(map(typeFromRep, args)), tycon).values()]  #115 (line in Coconut source)


                return (args if tycon in (list, tuple, Maybe, Either)  #107 (line in Coconut source)
                    else [*map(asTypeRep, _coconut_where_types_0),])  #108 (line in Coconut source)


        if not _coconut_match_check_1:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_inside', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #102 (line in Coconut source)




def instancesOf(t: TypeRep, known: Instances=()) -> Instances:  #119 (line in Coconut source)
    """
    instances :: Generalizable a => a -> Instances -> Instances
    -- a type's values, background, and name, and those of the types in it, before
    --  those that are known already
    """  #124 (line in Coconut source)
    return known if any((e.head.name == "tiers" and e.tp == t for e in known)) else reduce(  #125 (line in Coconut source)
        lambda so_far, t2: instancesOf(t2, so_far),  #126 (line in Coconut source)
        reversed(_types_inside(t)), [  #127 (line in Coconut source)
            Value("tiers", t, tiers(typeFromRep(t))),  #129 (line in Coconut source)
            Value("background", t, _background(t)),  #130 (line in Coconut source)
            *reifyName(typeFromRep(t)),  #131 (line in Coconut source)
            *known])  #132 (line in Coconut source)


# Properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instancesOf)  #119 (line in Coconut source)


class Option(_coconut.NamedTuple("Option", [("maxTests", 'int'), ("maxConditionSize", 'int'), ("instances", 'Instances'), ("background", '_coconut.typing.Sequence[Expr]')])):  #140 (line in Coconut source)
    """
    data Option = MaxTests Int | ExtraInstances Instances | MaxConditionSize Int
    -- how many tests there are, how large conditions can be, and what else
    --  to compare values by, call them, and make conditions of
    """  #150 (line in Coconut source)


    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('maxTests', 'maxConditionSize', 'instances', 'background')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        maxTests: int  #140 (line in Coconut source)
        maxConditionSize: int  #140 (line in Coconut source)
        instances: Instances  #140 (line in Coconut source)
        background: _coconut.typing.Sequence[Expr]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxTests, maxConditionSize, instances, background,) = _coconut.data_field_getters(4)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    def __new__(cls,  #140 (line in Coconut source)
        maxTests: int=500,  #141 (line in Coconut source)
        maxConditionSize: int=4,  #142 (line in Coconut source)
        instances: Instances=(),  #143 (line in Coconut source)
        background: _coconut.typing.Sequence[Expr]=()):  #144 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxTests, maxConditionSize, instances, background))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #140 (line in Coconut source)
        _field_defaults = {"maxTests": __new__.__defaults__[0], "maxConditionSize": __new__.__defaults__[1], "instances": __new__.__defaults__[2], "background": __new__.__defaults__[3]}  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxTests', 'maxConditionSize', 'instances', 'background'))  #140 (line in Coconut source)

if TYPE_CHECKING:  #153 (line in Coconut source)
    def _types_of(prop: T.Any, args: T.Tuple[T.Any, ...]) -> _coconut.typing.Sequence[T.Any]:  #153 (line in Coconut source)
        """The types of a property's arguments, and of those of a property that it gives."""  #153 (line in Coconut source)

        _coconut_case_item_9 = args  #156 (line in Coconut source)
        if _coconut.bool():  #156 (line in Coconut source)
            return []  #156 (line in Coconut source)
        _coconut_where_own_0 = _arguments_of(prop)  #164 (line in Coconut source)


        return [  #157 (line in Coconut source)
            *_coconut_where_own_0, *(  #158 (line in Coconut source)
                _types_of(prop(*args[:len(_coconut_where_own_0)]), args[len(_coconut_where_own_0):]) if  #160 (line in Coconut source)
                len(_coconut_where_own_0) < len(args) else [])]  #161 (line in Coconut source)

else:  #153 (line in Coconut source)
    @_coconut_match_params('0 prop, args', {"prop": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_coconut.typing.Sequence[T.Any]'})  #153 (line in Coconut source)
    def _types_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """The types of a property's arguments, and of those of a property that it gives."""  #153 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                if _coconut_match_args[1] == ():  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)

                return []  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prop")  #157 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #157 (line in Coconut source)
                _coconut_match_set_name_prop = _coconut_match_temp_24  #157 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_25  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                prop = _coconut_match_set_name_prop  #157 (line in Coconut source)
                args = _coconut_match_set_name_args  #157 (line in Coconut source)

                _coconut_where_own_0 = _arguments_of(prop)  #164 (line in Coconut source)


                return [*_coconut_where_own_0, *(_types_of(prop(*args[:len(_coconut_where_own_0)]), args[len(_coconut_where_own_0):]) if  #160 (line in Coconut source)
                        len(_coconut_where_own_0) < len(args) else [])]  #161 (line in Coconut source)


        if _coconut_match_check_2 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _types_of', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




class Tested():  #167 (line in Coconut source)
    """
    A property with its options: what it gives for some values (resultiers), and what
    there is to say about them (tinstances).
    """  #171 (line in Coconut source)

    def __init__(self, prop: T.Any, options: Option) -> None:  #173 (line in Coconut source)
        self.options = options  #174 (line in Coconut source)
        self.results: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], _coconut.typing.Callable[[], T.Any]])] = list(  #175 (line in Coconut source)
            _coconut_iter_getitem(flattenT(_tested(prop)), _coconut.slice(None, options.maxTests)))  #176 (line in Coconut source)
        first = self.results[0][0] if self.results else ()  #178 (line in Coconut source)
        self.types: _coconut.typing.Sequence[TypeRep] = [*map(asTypeRep, _types_of(prop, first)),]  #179 (line in Coconut source)
        self.prop: Expr = (  #180 (line in Coconut source)
            val(prop) if not self.types  #181 (line in Coconut source)
            else Value(  #182 (line in Coconut source)
                "prop",  #183 (line in Coconut source)
                reduce(lambda result, t: mkFunTy(t, result), reversed(self.types), boolTy),  #184 (line in Coconut source)
                _coconut_partial(_all_at_once, prop),  #185 (line in Coconut source)
                len(self.types)))  #186 (line in Coconut source)
        self.instances: _coconut.typing.Sequence[Expr] = [  #189 (line in Coconut source)
            *reduce(  #190 (line in Coconut source)
                lambda known, t: instancesOf(t, known),  #191 (line in Coconut source)
                reversed(self.types),  #192 (line in Coconut source)
                instancesOf(boolTy, instancesOf(asTypeRep(int)))),  #193 (line in Coconut source)
            *options.instances, *(  #195 (line in Coconut source)
                [Value("background", boolTy, options.background),]  #197 (line in Coconut source)
                if options.background  #198 (line in Coconut source)
                else [])]  #199 (line in Coconut source)
        backgrounds = [  #202 (line in Coconut source)
            e for known in self.instances if known.head.name == "background"  #203 (line in Coconut source)
            for e in known.head.value]  #204 (line in Coconut source)
        self.tests = Testing(  #206 (line in Coconut source)
            [*self.instances, *(e for e in backgrounds if e.head.name in ("==", "/="))],  #207 (line in Coconut source)
            options.maxTests)  #208 (line in Coconut source)
        self.atoms: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]] = _atoms(  #210 (line in Coconut source)
            options.maxConditionSize, self.tests, self.instances, backgrounds)  #211 (line in Coconut source)


    def expression(self, args: T.Tuple[T.Any, ...]) -> Expr:  #214 (line in Coconut source)
        """The property applied to these values."""  #215 (line in Coconut source)
        return reduce(App, [_as_expr(x, t) for x, t in zip(args, self.types)], self.prop)  #216 (line in Coconut source)


    @_coconut_tco  #218 (line in Coconut source)
    def names(self, e: Expr) -> _coconut.typing.Iterable[str]:  #218 (line in Coconut source)
        return _coconut_tail_call_of(lookupNames)(self.instances, e)  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def _all_at_once(prop: T.Any, *args: T.Any) -> T.Any:  #221 (line in Coconut source)
    """A property's result for all of its arguments, even if it takes them one after another."""  #222 (line in Coconut source)
    def _coconut_mock_0(prop, *args):  # type: (...) -> _coconut.typing.Any  #221 (line in Coconut source)
        return (prop, args,)  #221 (line in Coconut source)
    while True:  #221 (line in Coconut source)
        _coconut_where_own_1 = _arguments_of(prop)  #224 (line in Coconut source)
        _coconut_where_result_0 = prop(*args[:len(_coconut_where_own_1)])  #225 (line in Coconut source)


        if len(_coconut_where_own_1) >= len(args):  #223 (line in Coconut source)
            return _coconut_where_result_0  #223 (line in Coconut source)
        try:  #223 (line in Coconut source)
            _coconut_tre_check_0 = _all_at_once is _coconut_recursive_func_0  #223 (line in Coconut source)
        except _coconut.NameError:  #223 (line in Coconut source)
            _coconut_tre_check_0 = False  #223 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #223 (line in Coconut source)
            (prop, args,) = _coconut_mock_0(_coconut_where_result_0, *args[len(_coconut_where_own_1):])  #223 (line in Coconut source)
            continue  #223 (line in Coconut source)
        else:  #223 (line in Coconut source)
            return _coconut_tail_call_of(_all_at_once)(_coconut_where_result_0, *args[len(_coconut_where_own_1):])  #223 (line in Coconut source)
        return None  #221 (line in Coconut source)

_coconut_recursive_func_0 = _all_at_once  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_at_once)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _as_expr(x: T.Any, t: TypeRep) -> Expr:  #228 (line in Coconut source)
    if isFunTy(t):  #229 (line in Coconut source)
        return _coconut_tail_call_of(Value)("_", t, x)  #229 (line in Coconut source)
    return _coconut_tail_call_of(expr)(x, t)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_expr)  #228 (line in Coconut source)


def _atoms(  #233 (line in Coconut source)
    maxSize: int,  #234 (line in Coconut source)
    tests: Testing,  #235 (line in Coconut source)
    instances: Instances,  #236 (line in Coconut source)
    functions: _coconut.typing.Sequence[Expr]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #237 (line in Coconut source)
    """
    testableAtoms :: Testable a => a -> [[Expr]]
    -- what conditions up to this size can be made of: variables, functions,
    --  and values, with the smallest first
    """  #243 (line in Coconut source)
    _coconut_where_holes_0 = sorted((  #256 (line in Coconut source)
            Value("_", t, undefinedVar)  #258 (line in Coconut source)
            for t in typesIn(map(typ, functions))  #259 (line in Coconut source)
            if tests.tiersFor(t) is not None  #260 (line in Coconut source)
            and any((e.head.name == "tiers" and e.tp == t for e in instances))),  #261 (line in Coconut source)
        key=exprKey)  #263 (line in Coconut source)


    # Generalizations:


    return [  #244 (line in Coconut source)
            [*(_coconut_where_holes_0 if n == 0 else []), *(  #246 (line in Coconut source)
                _as_expr(x, typ(e))  #248 (line in Coconut source)
                for e in instances if e.head.name == "tiers"  #249 (line in Coconut source)
                for x in ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (e.head.value.at(n),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(e.head.value.at(n)))),  #250 (line in Coconut source)
            *(functions if n == 0 else [])]  #252 (line in Coconut source)
        for n in range(maxSize)]  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atoms)  #233 (line in Coconut source)


def candidateHoleGeneralizations(should: _coconut.typing.Callable[[Expr], bool], e: Expr) -> _coconut.typing.Sequence[Expr]:  #270 (line in Coconut source)
    """
    candidateHoleGeneralizations :: (Expr -> Bool) -> Expr -> [Expr]
    -- an expression with holes in place of some of its parts
    """  #274 (line in Coconut source)
    _coconut_where_hole_0 = [holeAsTypeOf(e),] if should(e) else []  #285 (line in Coconut source)
    _coconut_where_funcs_0, _coconut_where_args_0 = ((  #286 (line in Coconut source)
            candidateHoleGeneralizations(should, e.func),  #288 (line in Coconut source)
            candidateHoleGeneralizations(should, e.arg)) if  #289 (line in Coconut source)
        (isinstance)(e, App)  #290 (line in Coconut source)
        else ([], []))  #291 (line in Coconut source)


    return (  #275 (line in Coconut source)
            [*_coconut_where_hole_0,  #277 (line in Coconut source)
            *(App(f, x) for f in _coconut_where_funcs_0 for x in _coconut_where_args_0),  #278 (line in Coconut source)
            *(App(f, e.arg) for f in _coconut_where_funcs_0),  #279 (line in Coconut source)
            *(App(e.func, x) for x in _coconut_where_args_0)] if  #280 (line in Coconut source)
        (isinstance)(e, App)  #281 (line in Coconut source)
        else [] if T.cast(Value, e).isVar  #282 (line in Coconut source)
        else _coconut_where_hole_0)  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(candidateHoleGeneralizations)  #270 (line in Coconut source)


def fastCandidateGeneralizations(should: _coconut.typing.Callable[[Expr], bool], e: Expr) -> T.Iterator[Expr]:  #295 (line in Coconut source)
    """
    fastCandidateGeneralizations :: (Expr -> Bool) -> Expr -> [Expr]
    -- and then with every choice of variables for the holes
    """  #299 (line in Coconut source)
    return (  #300 (line in Coconut source)
        new  #301 (line in Coconut source)
        for schema in candidateHoleGeneralizations(should, e)  #302 (line in Coconut source)
        for new in fastCanonicalVariations(schema))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fastCandidateGeneralizations)  #295 (line in Coconut source)


def candidateGeneralizations(should: _coconut.typing.Callable[[Expr], bool], e: Expr) -> _coconut.typing.Sequence[Expr]:  #307 (line in Coconut source)
    """
    candidateGeneralizations :: (Expr -> Bool) -> Expr -> [Expr]
    """  #310 (line in Coconut source)
    return [*map(canonicalize, fastCandidateGeneralizations(should, e)),]  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(candidateGeneralizations)  #307 (line in Coconut source)


def counterExampleGeneralizations(tests: Testing, e: Expr) -> _coconut.typing.Sequence[Expr]:  #314 (line in Coconut source)
    """
    counterExampleGeneralizations :: (Expr -> [Expr]) -> Expr -> [Expr]
    -- those that are False for any values of their variables, without those
    --  that are instances of others
    """  #319 (line in Coconut source)
    return (list)((map)(canonicalize, reduce(  #320 (line in Coconut source)
        lambda found, new: found if any(  #321 (line in Coconut source)
            ((isInstanceOf)(new, other) for other in found)  #322 (line in Coconut source)
        ) or not tests.isFalse(new)  #323 (line in Coconut source)
        else [*found, new],  #324 (line in Coconut source)
        fastCandidateGeneralizations(tests.isListable, e), [])))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExampleGeneralizations)  #314 (line in Coconut source)


def conditionalCounterExampleGeneralizations(  #330 (line in Coconut source)
    tests: Testing,  #331 (line in Coconut source)
    maxConditionSize: int,  #332 (line in Coconut source)
    atoms: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]],  #333 (line in Coconut source)
    e: Expr  #334 (line in Coconut source)
    ) -> T.Iterator[Expr]:  #335 (line in Coconut source)
    """
    conditionalCounterExampleGeneralizations :: Int -> [[Expr]] -> (Expr -> [Expr]) -> (Expr -> Expr -> Expr) -> Expr -> [Expr]
    -- those that are False whenever a condition is True, as prop x && condition
    """  #339 (line in Coconut source)
    _coconut_where_thy_0, _coconut_where_tiers__0 = theoryAndRepresentativesFromAtoms(tests, maxConditionSize, atoms)  #346 (line in Coconut source)
    _coconut_where_conditions_0 = [c for tier in _coconut_where_tiers__0 for c in tier if typ(c) == boolTy]  #347 (line in Coconut source)


    return (  #340 (line in Coconut source)
        canonicalize(_and(new, condition))  #341 (line in Coconut source)
        for new in fastCandidateGeneralizations(tests.isListable, e)  #342 (line in Coconut source)
        for condition in [weakestCondition(tests, _coconut_where_thy_0, _coconut_where_conditions_0, new),]  #343 (line in Coconut source)
        if condition not in (val(True), val(False)))  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditionalCounterExampleGeneralizations)  #330 (line in Coconut source)


_coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool, bool], bool]  #350 (line in Coconut source)
_and: Expr = value("&&", (_coconut_bool_and), _coconut.Annotated['_coconut.typing.Callable[[bool, bool], bool]', _coconut_type_expr_1])  #350 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #350 (line in Coconut source)


def candidateConditions(  #353 (line in Coconut source)
    tests: Testing,  #354 (line in Coconut source)
    thy: Thy,  #355 (line in Coconut source)
    conditions: _coconut.typing.Sequence[Expr],  #356 (line in Coconut source)
    e: Expr) -> _coconut.typing.Sequence[Expr]:  #357 (line in Coconut source)
    """
    candidateConditions :: (Expr -> [Expr]) -> (Thy,[Expr]) -> Expr -> [Expr]
    -- the conditions about an expression's variables
    """  #362 (line in Coconut source)
    return [  #363 (line in Coconut source)
        val(True), *(  #364 (line in Coconut source)
            c for c, _ in classesFromSchemasAndVariables(thy, e.nubVars, conditions)  #366 (line in Coconut source)
            if hasVar(c) and not isAssignment(c) and not _once(tests.results(c)))]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(candidateConditions)  #353 (line in Coconut source)


def _once(results: _coconut.typing.Sequence[T.Any]) -> bool:  #372 (line in Coconut source)
    """Whether a condition is only True once, which says what its variables are."""  #373 (line in Coconut source)
    return len(results) > 1 and sum((r is True for r in results)) == 1  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_once)  #372 (line in Coconut source)


def validConditions(tests: Testing, thy: Thy, conditions: _coconut.typing.Sequence[Expr], e: Expr) -> _coconut.typing.Sequence[Expr]:  #377 (line in Coconut source)
    """
    validConditions :: (Thy,[Expr]) -> (Expr -> [Expr]) -> Expr -> [Expr]
    -- those for which the expression is never True
    """  #381 (line in Coconut source)
    return [*(  #382 (line in Coconut source)
            c for c in candidateConditions(tests, thy, conditions, e)  #384 (line in Coconut source)
            if not any(  #385 (line in Coconut source)
                (r is True and holds is True  #386 (line in Coconut source)
                for r, holds in zip(tests.results(e), tests.results(c, e.nubVars))))),  #387 (line in Coconut source)
        val(False)]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validConditions)  #377 (line in Coconut source)


def weakestCondition(tests: Testing, thy: Thy, conditions: _coconut.typing.Sequence[Expr], e: Expr) -> Expr:  #394 (line in Coconut source)
    """
    weakestCondition :: (Thy,[Expr]) -> (Expr -> [Expr]) -> Expr -> Expr
    -- the one that's True most often
    """  #398 (line in Coconut source)
    return max(  #399 (line in Coconut source)
        validConditions(tests, thy, conditions, e),  #400 (line in Coconut source)
        key=(lambda c: sum((r is True for r in tests.results(c, e.nubVars)))))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weakestCondition)  #394 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def canonicalizeUsingHolesWith(names: _coconut.typing.Callable[[Expr], _coconut.typing.Iterable[str]], e: Expr) -> Expr:  #405 (line in Coconut source)
    """
    canonicalizeUsingHolesWith :: (Expr -> [String]) -> Expr -> Expr
    -- with the usual names for variables, and _ for those that appear once
    """  #409 (line in Coconut source)
    _coconut_where_shown_0 = substituteValues(  #414 (line in Coconut source)
        e, {v: holeAsTypeOf(v) for v in e.nubVars if vars(e).count(v) == 1})  #415 (line in Coconut source)

    return _coconut_tail_call_of(substituteValues)(  #410 (line in Coconut source)
        _coconut_where_shown_0,  #411 (line in Coconut source)
        canonicalizationWith(names, fold([v for v in vars(_coconut_where_shown_0) if not isHole(v)])))  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeUsingHolesWith)  #405 (line in Coconut source)
