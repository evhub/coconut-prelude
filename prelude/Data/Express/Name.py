#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x344bda31

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Express/Name.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Name: what variables of a type are called: x for a number, xs for
a list of them, p for a bool.

A type can say what its variables are called with a static method
__variableName__.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from fractions import Fraction as _Fraction  #10 (line in Coconut source)

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #14 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #14 (line in Coconut source)
from prelude.Data.Express.Utils import variableNamesFromTemplate  #14 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #15 (line in Coconut source)
from prelude.Test.SmallCheck.Series import Char  #16 (line in Coconut source)


_NAMES: T.Mapping[T.Any, str] = {  #19 (line in Coconut source)
    bool: "p",  #20 (line in Coconut source)
    str: "cs",  #21 (line in Coconut source)
    Char: "c",  #22 (line in Coconut source)
    Ordering: "o",  #23 (line in Coconut source)
    _Fraction: "q"}  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def name(tp: T.Any) -> str:  #28 (line in Coconut source)
    """
    name :: Name a => a -> String
    -- what a variable of a type is called first
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(_name_of)(asTypeRep(tp))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #28 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _name_of(t: TypeRep) -> str:  #36 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #36 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(TypeRep, 2)[0] or TypeRep):  #36 (line in Coconut source)
                pass  #36 (line in Coconut source)
            else:  #36 (line in Coconut source)
                _coconut.match_must_be_total(t)  #36 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #47 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        if isFunTy(t):  #38 (line in Coconut source)
            return "f"  #38 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #39 (line in Coconut source)
            _coconut_case_tycon_0 = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_case_tycon_0 in _NAMES:  #39 (line in Coconut source)
                return _NAMES[_coconut_case_tycon_0]  #39 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut_case_elem_0 = _coconut_sentinel  #40 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #40 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 1  #40 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #40 (line in Coconut source)
                return _name_of(_coconut_case_elem_0) + "s"  #40 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #41 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut_sentinel  #41 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #41 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #41 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 0  #41 (line in Coconut source)
            if _coconut_case_tycon_2 is tuple:  #41 (line in Coconut source)
                return "u"  #41 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #42 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_case_elem_1 = _coconut_sentinel  #42 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #42 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #42 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #42 (line in Coconut source)
            if _coconut_case_tycon_3 is Maybe:  #42 (line in Coconut source)
                return "m" + _name_of(_coconut_case_elem_1)  #42 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #43 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_case_args_0 = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_case_tycon_4 is Either and _coconut_case_args_0:  #43 (line in Coconut source)
                return "e" + _names_together(_coconut_case_args_0)  #44 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #45 (line in Coconut source)
            _coconut_case_tycon_5 = _coconut_case_args_1 = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_case_tycon_5 is tuple and len(_coconut_case_args_1) < 4:  #45 (line in Coconut source)
                return _names_together(_coconut_case_args_1)  #46 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #47 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut_case_args_2 = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_case_tycon_6 is tuple:  #47 (line in Coconut source)
                return "".join(map(_name_of, _coconut_case_args_2))  #47 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #48 (line in Coconut source)
            _coconut_case_tycon_7 = _coconut_sentinel  #48 (line in Coconut source)
            return (method(_coconut_case_tycon_7, "__variableName__")() if (defines)(_coconut_case_tycon_7, "__variableName__")  #49 (line in Coconut source)
                else "x")  #50 (line in Coconut source)


        raise _coconut.NotImplementedError  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'TypeRep', "return": 'str'})  #36 (line in Coconut source)
    def _name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #38 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_1  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                t = _coconut_match_set_name_t  #38 (line in Coconut source)
                if isFunTy(t):  #38 (line in Coconut source)

                    return "f"  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if not TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #39 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #39 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_0[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #39 (line in Coconut source)
                            _coconut_match_check_0 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, TypeRep, 'TypeRep', 2, ())  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #39 (line in Coconut source)
                    if tycon in _NAMES:  #39 (line in Coconut source)

                        return _NAMES[tycon]  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        _coconut_match_check_0 = False  #39 (line in Coconut source)
                        if not TYPE_CHECKING:  #39 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #40 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_3 else _coconut_match_temp_3  # type: _coconut_matched_fields  #40 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_4[0]  #40 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[1]  #40 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #40 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_match_temp_5[0]  #40 (line in Coconut source)
                                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                    _coconut_match_check_0 = True  #40 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #40 (line in Coconut source)
                            _coconut_match_check_0 = None  #40 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, TypeRep, 'TypeRep', 2, ())  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #40 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #40 (line in Coconut source)
                    if tycon is list:  #40 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #40 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (elem,)) if tycon is list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #40 (line in Coconut source)

                        return _name_of(elem) + "s"  #40 (line in Coconut source)
                    else:  #40 (line in Coconut source)
                        _coconut_match_check_0 = False  #40 (line in Coconut source)
                        if not TYPE_CHECKING:  #40 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #41 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #41 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_7[0]  #41 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #41 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_0 = True  #41 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #41 (line in Coconut source)
                            _coconut_match_check_0 = None  #41 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, TypeRep, 'TypeRep', 2, ())  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #41 (line in Coconut source)
                    if tycon is tuple:  #41 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #41 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, ()) if tycon is tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #41 (line in Coconut source)

                        return "u"  #41 (line in Coconut source)
                    else:  #41 (line in Coconut source)
                        _coconut_match_check_0 = False  #41 (line in Coconut source)
                        if not TYPE_CHECKING:  #41 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #42 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #42 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_10[0]  #42 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[1]  #42 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #42 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_match_temp_11[0]  #42 (line in Coconut source)
                                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                    _coconut_match_check_0 = True  #42 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #42 (line in Coconut source)
                            _coconut_match_check_0 = None  #42 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, TypeRep, 'TypeRep', 2, ())  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #42 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #42 (line in Coconut source)
                    if tycon is Maybe:  #42 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #42 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (elem,)) if tycon is Maybe)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)

                        return "m" + _name_of(elem)  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut_match_check_0 = False  #42 (line in Coconut source)
                        if not TYPE_CHECKING:  #42 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #43 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #43 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_13[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_13[1]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #43 (line in Coconut source)
                            _coconut_match_check_0 = None  #43 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, TypeRep, 'TypeRep', 2, ())  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #43 (line in Coconut source)
                    args = _coconut_match_set_name_args  #43 (line in Coconut source)
                    if tycon is Either and args:  #43 (line in Coconut source)

                        return "e" + _names_together(args)  #44 (line in Coconut source)
                    else:  #43 (line in Coconut source)
                        _coconut_match_check_0 = False  #43 (line in Coconut source)
                        if not TYPE_CHECKING:  #43 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #45 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_14 else _coconut_match_temp_14  # type: _coconut_matched_fields  #45 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_15[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_15[1]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #45 (line in Coconut source)
                            _coconut_match_check_0 = None  #45 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_14, TypeRep, 'TypeRep', 2, ())  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #45 (line in Coconut source)
                    args = _coconut_match_set_name_args  #45 (line in Coconut source)
                    if tycon is tuple and len(args) < 4:  #45 (line in Coconut source)

                        return _coconut_tail_call_of(_names_together)(args)  #46 (line in Coconut source)
                    else:  #45 (line in Coconut source)
                        _coconut_match_check_0 = False  #45 (line in Coconut source)
                        if not TYPE_CHECKING:  #45 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #47 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #47 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_17[0]  #47 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_17[1]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_0 = True  #47 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #47 (line in Coconut source)
                            _coconut_match_check_0 = None  #47 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, TypeRep, 'TypeRep', 2, ())  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #47 (line in Coconut source)
                    args = _coconut_match_set_name_args  #47 (line in Coconut source)
                    if tycon is tuple:  #47 (line in Coconut source)

                        return "".join(map(_name_of, args))  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        _coconut_match_check_0 = False  #47 (line in Coconut source)
                        if not TYPE_CHECKING:  #47 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #48 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_19[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, TypeRep, 'TypeRep', 2, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #48 (line in Coconut source)

                    if (defines)(tycon, "__variableName__"):  #49 (line in Coconut source)
                        return _coconut_tail_call_of(method(tycon, "__variableName__"))()  #49 (line in Coconut source)
                    return "x"  #50 (line in Coconut source)



        if not _coconut_match_check_0:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _name_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #36 (line in Coconut source)




def _names_together(ts: _coconut.typing.Sequence[TypeRep]) -> str:  #54 (line in Coconut source)
    """A different name for each of them: xy for two numbers."""  #55 (line in Coconut source)
    return "".join(  #56 (line in Coconut source)
        reduce(  #57 (line in Coconut source)
            lambda before, t: [  #58 (line in Coconut source)
                *before,  #59 (line in Coconut source)
                next(iter(  #60 (line in Coconut source)
                    (n for n in variableNamesFromTemplate(_name_of(t)) if n not in before)))],  #61 (line in Coconut source)
            ts, []))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_together)  #54 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def names(tp: T.Any) -> _coconut.typing.Iterable[str]:  #70 (line in Coconut source)
    """
    names :: Name a => a -> [String]
    -- all that variables of a type are called, without an end
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(variableNamesFromTemplate)(name(tp))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #70 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "name",  #79 (line in Coconut source)
    "names",  #80 (line in Coconut source)
    "variableNamesFromTemplate"]  #81 (line in Coconut source)
