#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10b9a9ab

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Control/Category.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Category: identity and composition.

Functions are a Category, where (<<<) is Coconut's <.. and (>>>) is
Coconut's ..>. So are the Kleisli arrows of Control.Arrow, and any type with
an __andThen__(self, other) method: self >>> other.

A plain function composed with another kind of arrow is lifted into it with
its __arr__ static method, so id (and Control.Arrow's arr(f), which is f)
works as the identity (and as a pure arrow) of every Category.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.instances import noInstance  #15 (line in Coconut source)
from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.types import id  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.types import bot  # NOQA (re-exported)  #17 (line in Coconut source)


class SupportsAndThen(T.Protocol):  #20 (line in Coconut source)
    """Any morphism of a Category other than functions."""  #21 (line in Coconut source)
    def __andThen__(self, other: T.Any, /) -> T.Any:  #22 (line in Coconut source)
        return bot  #22 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def _is_arrow(f: T.Any) -> bool:  #25 (line in Coconut source)
    """Whether f is a morphism of a Category other than functions."""  #26 (line in Coconut source)
    return _coconut_tail_call_of((defines))(f, "__andThen__")  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_arrow)  #25 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def liftArrow(f: T.Any, example: T.Any) -> T.Any:  #30 (line in Coconut source)
        """
    liftArrow(f, example) is f as an arrow of the same type as example,
    lifting it with arr if it's a function and example isn't one.
    """  #30 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('0 f, example', {"f": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #34 (line in Coconut source)
    def liftArrow(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)
        """
    liftArrow(f, example) is f as an arrow of the same type as example,
    lifting it with arr if it's a function and example isn't one.
    """  #30 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #30 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
        if TYPE_CHECKING:  #30 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #30 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #30 (line in Coconut source)
        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #36 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                f = _coconut_sentinel  #36 (line in Coconut source)
                example = _coconut_sentinel  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #36 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #36 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #36 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_1  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #36 (line in Coconut source)
                    f = _coconut_match_set_name_f  #36 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #36 (line in Coconut source)
                    example = _coconut_match_set_name_example  #36 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_arrow(f) or not _is_arrow(example)):  #36 (line in Coconut source)
                _coconut_match_check_0 = False  #36 (line in Coconut source)

            if _coconut_match_check_0:  #36 (line in Coconut source)

                    if TYPE_CHECKING:  #36 (line in Coconut source)
                        assert _is_arrow(f) or not _is_arrow(example)  #36 (line in Coconut source)
                    return f  #36 (line in Coconut source)

        if not _coconut_match_check_0:  #37 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #37 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                f = _coconut_sentinel  #37 (line in Coconut source)
                example = _coconut_sentinel  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #37 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #37 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #37 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_2  #37 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_match_check_0:  #37 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #37 (line in Coconut source)
                    f = _coconut_match_set_name_f  #37 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #37 (line in Coconut source)
                    example = _coconut_match_set_name_example  #37 (line in Coconut source)

            if _coconut_match_check_0:  #37 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(f, example)  #37 (line in Coconut source)

        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #38 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                f = _coconut_sentinel  #38 (line in Coconut source)
                example = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #38 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #38 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_4  #38 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_5  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #38 (line in Coconut source)
                    f = _coconut_match_set_name_f  #38 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #38 (line in Coconut source)
                    example = _coconut_match_set_name_example  #38 (line in Coconut source)
            if _coconut_match_check_0 and not (f is ident and (defines)(example, "__id__")):  #38 (line in Coconut source)
                _coconut_match_check_0 = False  #38 (line in Coconut source)

            if _coconut_match_check_0:  #38 (line in Coconut source)

                    if TYPE_CHECKING:  #38 (line in Coconut source)
                        assert f is ident and (defines)(example, "__id__")  #38 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__id__"))()  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #39 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                f = _coconut_sentinel  #39 (line in Coconut source)
                example = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #39 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #39 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_6  #39 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_7  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #39 (line in Coconut source)
                    f = _coconut_match_set_name_f  #39 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #39 (line in Coconut source)
                    example = _coconut_match_set_name_example  #39 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(example, "__arr__")):  #39 (line in Coconut source)
                _coconut_match_check_0 = False  #39 (line in Coconut source)

            if _coconut_match_check_0:  #39 (line in Coconut source)

                    if TYPE_CHECKING:  #39 (line in Coconut source)
                        assert (defines)(example, "__arr__")  #39 (line in Coconut source)
                    return _coconut_tail_call_of(method(example, "__arr__"))(f)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                example = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #40 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #40 (line in Coconut source)
                    example = _coconut_match_set_name_example  #40 (line in Coconut source)

            if _coconut_match_check_0:  #40 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("Arrow", example)  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def liftArrow:', _coconut_match_args)  #30 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #43 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #43 (line in Coconut source)
    @_coconut.typing.overload  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def andThen(f: SupportsAndThen, g: T.Any) -> T.Any:  #43 (line in Coconut source)
        """
    (>>>) :: Category cat => cat a b -> cat b c -> cat a c
    -- for functions, Coconut's f ..> g
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    @_coconut.typing.overload  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def andThen(f: T.Any, g: SupportsAndThen) -> T.Any:  #43 (line in Coconut source)
        """
    (>>>) :: Category cat => cat a b -> cat b c -> cat a c
    -- for functions, Coconut's f ..> g
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    @_coconut.typing.overload  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def andThen(f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_C_0]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]:  #43 (line in Coconut source)
        """
    (>>>) :: Category cat => cat a b -> cat b c -> cat a c
    -- for functions, Coconut's f ..> g
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def andThen(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    (>>>) :: Category cat => cat a b -> cat b c -> cat a c
    -- for functions, Coconut's f ..> g
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #47 (line in Coconut source)
    def andThen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    (>>>) :: Category cat => cat a b -> cat b c -> cat a c
    -- for functions, Coconut's f ..> g
    """  #43 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #43 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #51 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                f = _coconut_sentinel  #51 (line in Coconut source)
                g = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #51 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #51 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_9):  #51 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_9  #51 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_10  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #51 (line in Coconut source)
                    f = _coconut_match_set_name_f  #51 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #51 (line in Coconut source)
                    g = _coconut_match_set_name_g  #51 (line in Coconut source)

            if _coconut_match_check_1:  #51 (line in Coconut source)

                    return _coconut_tail_call_of(method(f, "__andThen__"))(liftArrow(g, f))  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #52 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                f = _coconut_sentinel  #52 (line in Coconut source)
                g = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #52 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #52 (line in Coconut source)
                if (_is_arrow)(_coconut_match_temp_12):  #52 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_11  #52 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_12  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #52 (line in Coconut source)
                    f = _coconut_match_set_name_f  #52 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #52 (line in Coconut source)
                    g = _coconut_match_set_name_g  #52 (line in Coconut source)

            if _coconut_match_check_1:  #52 (line in Coconut source)

                    return _coconut_tail_call_of(method(liftArrow(f, g), "__andThen__"))(g)  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #53 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                f = _coconut_sentinel  #53 (line in Coconut source)
                g = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #53 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #53 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_13  #53 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_14  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #53 (line in Coconut source)
                    f = _coconut_match_set_name_f  #53 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #53 (line in Coconut source)
                    g = _coconut_match_set_name_g  #53 (line in Coconut source)

            if _coconut_match_check_1:  #53 (line in Coconut source)

                    return _coconut_base_compose(f, (g, 0, False))  #53 (line in Coconut source)



        if _coconut_match_check_1 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def andThen[A, B, C]:', _coconut_match_args)  #43 (line in Coconut source)




if TYPE_CHECKING:  #56 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #56 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #56 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #56 (line in Coconut source)
    @_coconut.typing.overload  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def dot(f: SupportsAndThen, g: T.Any) -> T.Any:  #56 (line in Coconut source)
        """
    (.) :: Category cat => cat b c -> cat a b -> cat a c
    (<<<) = (.)
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
    @_coconut.typing.overload  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def dot(f: T.Any, g: SupportsAndThen) -> T.Any:  #56 (line in Coconut source)
        """
    (.) :: Category cat => cat b c -> cat a b -> cat a c
    (<<<) = (.)
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
    @_coconut.typing.overload  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def dot(f: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_1], g: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_C_1]:  #56 (line in Coconut source)
        """
    (.) :: Category cat => cat b c -> cat a b -> cat a c
    (<<<) = (.)
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def dot(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    (.) :: Category cat => cat b c -> cat a b -> cat a c
    (<<<) = (.)
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 f, g')  #60 (line in Coconut source)
    def dot(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    (.) :: Category cat => cat b c -> cat a b -> cat a c
    (<<<) = (.)
    """  #56 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #56 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #56 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #56 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_2:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                f = _coconut_sentinel  #64 (line in Coconut source)
                g = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #64 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #64 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_15  #64 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_16  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_2 = True  #64 (line in Coconut source)
            if _coconut_match_check_2:  #64 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #64 (line in Coconut source)
                    f = _coconut_match_set_name_f  #64 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #64 (line in Coconut source)
                    g = _coconut_match_set_name_g  #64 (line in Coconut source)

            if _coconut_match_check_2:  #64 (line in Coconut source)

                    return _coconut_tail_call_of(andThen)(g, f)  #64 (line in Coconut source)



        if _coconut_match_check_2 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dot[A, B, C]:', _coconut_match_args)  #56 (line in Coconut source)




__all__ = ["id", "dot", "andThen", "SupportsAndThen", "liftArrow"]  #67 (line in Coconut source)
