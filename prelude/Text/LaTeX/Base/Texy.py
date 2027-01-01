#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x171eca86

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Texy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Texy (the HaTeX package): values as LaTeX, in the way that
math is written. Your own types can be, if they have a __texy__() method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #12 (line in Coconut source)
from prelude.Numeric import showFFloat  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import protectString  #15 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #25 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #25 (line in Coconut source)


class Texy(T.Protocol):  #28 (line in Coconut source)
    """
    class Texy t where
        texy :: LaTeXC l => t -> l
    -- implemented by the __texy__() method
    """  #33 (line in Coconut source)
    def __texy__(self) -> LaTeX:  #34 (line in Coconut source)
        ...  #34 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #34 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def texy(x: T.Any) -> LaTeX:  #37 (line in Coconut source)
        """
    texy :: (Texy t, LaTeXC l) => t -> l
    -- a str is escaped, a Fraction is a fraction (which takes math), and a tuple
    --  or a list is between parentheses or square brackets that are big enough
    """  #37 (line in Coconut source)

        _coconut_case_x_0 = x  #44 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__texy__"):  #44 (line in Coconut source)
            return method(_coconut_case_x_0, "__texy__")()  #44 (line in Coconut source)
        if _coconut.isinstance(x, str):  #45 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #45 (line in Coconut source)
            return TeXRaw(protectString(_coconut_case_x_1))  #45 (line in Coconut source)
        _coconut_case_item_0 = x  #46 (line in Coconut source)
        if _coconut.bool():  #46 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #46 (line in Coconut source)
            return TeXRaw(protectString(show(_coconut_case_x_2)))  #46 (line in Coconut source)
        _coconut_case_item_1 = x  #47 (line in Coconut source)
        if _coconut.bool():  #47 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #47 (line in Coconut source)
            return rendertex(_coconut_case_x_3)  #47 (line in Coconut source)
        if _coconut.isinstance(x, float):  #48 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #48 (line in Coconut source)
            return TeXRaw(showFFloat(nothing, _coconut_case_x_4)(""))  #48 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #49 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #49 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #49 (line in Coconut source)
            return TeXComm(  #49 (line in Coconut source)
                "frac", (FixArg(texy(_coconut_case_x_5.numerator)), FixArg(texy(_coconut_case_x_5.denominator))))  #50 (line in Coconut source)
        _coconut_case_item_2 = x  #52 (line in Coconut source)
        if _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, tuple)  #52 (line in Coconut source)
            if type(_coconut_case_xs_0) is tuple:  #52 (line in Coconut source)
                return _enclosed("()", _coconut_case_xs_0)  #52 (line in Coconut source)
        if _coconut.isinstance(x, list):  #53 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #53 (line in Coconut source)
            return _enclosed("[]", _coconut_case_xs_1)  #53 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #54 (line in Coconut source)
        if (defines)(_coconut_case_x_6, "__render__"):  #54 (line in Coconut source)
            return TeXRaw(protectString(render(_coconut_case_x_6)))  #54 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #55 (line in Coconut source)
        return noInstance("Texy", _coconut_case_x_7)  #55 (line in Coconut source)


else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'LaTeX'})  #37 (line in Coconut source)
    def texy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)
        """
    texy :: (Texy t, LaTeXC l) => t -> l
    -- a str is escaped, a Fraction is a fraction (which takes math), and a tuple
    --  or a list is between parentheses or square brackets that are big enough
    """  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                if (defines)(x, "__texy__"):  #44 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__texy__"))()  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)

                return _coconut_tail_call_of(TeXRaw)(protectString(x))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #46 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (bool, Fixed)):  #46 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                x = _coconut_match_set_name_x  #46 (line in Coconut source)

                return _coconut_tail_call_of(TeXRaw)(protectString(show(x)))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, Measure)):  #47 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                x = _coconut_match_set_name_x  #47 (line in Coconut source)

                return _coconut_tail_call_of(rendertex)(x)  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, float):  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return _coconut_tail_call_of(TeXRaw)(showFFloat(nothing, x)(""))  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _Fraction):  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)

                return _coconut_tail_call_of(TeXComm)(  #49 (line in Coconut source)
                    "frac", (FixArg(texy(x.numerator)), FixArg(texy(x.denominator))))  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #52 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, tuple):  #52 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #52 (line in Coconut source)
                if type(xs) is tuple:  #52 (line in Coconut source)

                    return _coconut_tail_call_of(_enclosed)("()", xs)  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #53 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, list):  #53 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #53 (line in Coconut source)

                return _coconut_tail_call_of(_enclosed)("[]", xs)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                if (defines)(x, "__render__"):  #54 (line in Coconut source)

                    return _coconut_tail_call_of(TeXRaw)(protectString(render(x)))  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Texy", x)  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def texy', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




@_coconut_tco  #58 (line in Coconut source)
def _enclosed(ends: str, xs: _coconut.typing.Sequence[T.Any]) -> LaTeX:  #58 (line in Coconut source)
    return _coconut_tail_call_of(joined)([  #58 (line in Coconut source)
        TeXCommS("left" + ends[0]),  #59 (line in Coconut source)
        *(l for i, x in enumerate(xs) for l in ([TeXRaw(","), texy(x)] if i else [texy(x),])),  #60 (line in Coconut source)
        TeXCommS("right" + ends[1])])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enclosed)  #58 (line in Coconut source)


__all__ = [  #65 (line in Coconut source)
    "Texy",  #66 (line in Coconut source)
    "texy"]  #67 (line in Coconut source)
