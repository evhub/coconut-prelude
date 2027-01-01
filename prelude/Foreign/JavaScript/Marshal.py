#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54d78d36

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/Marshal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.Marshal (the threepenny-gui package): values from here in
code for a browser, and the other way around.

    ffi("$(%1).prop('checked', %2)", "#subscribe", True)   # the code $("#subscribe").prop('checked', true)

What can be an argument is anything that Data.Aeson has a toJSON for, a
JSObject, and anything with a __toJS__ method that gives code. What can be a
result is anything that it has a fromJSON for, a JSObject, or a JSObject[]:
which of them is the type that a call is given.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #16 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.Data.Aeson import encode  #21 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #21 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #21 (line in Coconut source)
from prelude.Data.Aeson.Types import Error  #22 (line in Coconut source)
from prelude.Data.Aeson.Types import Success  #22 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import HsEvent  #23 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import JSObject  #23 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import JSPtr  #23 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Window  #23 (line in Coconut source)
from prelude.Foreign.RemotePtr import addFinalizer  #26 (line in Coconut source)
from prelude.Foreign.RemotePtr import Coupon  #26 (line in Coconut source)
from prelude.Foreign.RemotePtr import lookup  #26 (line in Coconut source)
from prelude.Foreign.RemotePtr import newCoupon  #26 (line in Coconut source)
from prelude.Foreign.RemotePtr import RemotePtr  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #29 (line in Coconut source)
from prelude.util import type_parts  #30 (line in Coconut source)
from prelude.util import unalias  #30 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def render(x: T.Any) -> str:  #33 (line in Coconut source)
        """
    render :: ToJS a => a -> JSCode
    -- code for a value
    """  #33 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(JSObject, _coconut.typing.cast(JSObject, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #39 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #39 (line in Coconut source)
            _coconut_case_x_0 = x  #39 (line in Coconut source)
            return f"Haskell.deRefStablePtr({render(_coconut_case_x_0.coupon)})"  #39 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RemotePtr, _coconut.typing.cast(RemotePtr, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #40 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #40 (line in Coconut source)
            _coconut_case_x_1 = x  #40 (line in Coconut source)
            return render(_coconut_case_x_1.coupon)  #40 (line in Coconut source)
        _coconut_case_x_2 = x  #41 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__toJS__"):  #41 (line in Coconut source)
            return method(_coconut_case_x_2, "__toJS__")()  #41 (line in Coconut source)
        xs = _coconut_sentinel  #42 (line in Coconut source)
        if (_coconut.isinstance)(xs, list) or _is_plain_tuple(xs):  #42 (line in Coconut source)
            return ("[" + ",".join(map(render, xs)) + "]")  #43 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #45 (line in Coconut source)
        return encode(_coconut_case_x_3).decode("utf-8")  #45 (line in Coconut source)


else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #33 (line in Coconut source)
    def render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    render :: ToJS a => a -> JSCode
    -- code for a value
    """  #33 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #33 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #33 (line in Coconut source)
        while True:  #33 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #39 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, JSObject):  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)

                    return f"Haskell.deRefStablePtr({render(x.coupon)})"  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, RemotePtr):  #40 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)

                    try:  #40 (line in Coconut source)
                        _coconut_tre_check_0 = render is _coconut_recursive_func_0  #40 (line in Coconut source)
                    except _coconut.NameError:  #40 (line in Coconut source)
                        _coconut_tre_check_0 = False  #40 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #40 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.coupon)  #40 (line in Coconut source)
                        continue  #40 (line in Coconut source)
                    else:  #40 (line in Coconut source)
                        return _coconut_tail_call_of(render)(x.coupon)  #40 (line in Coconut source)


            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    if (defines)(x, "__toJS__"):  #41 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJS__"))()  #41 (line in Coconut source)
                    else:  #41 (line in Coconut source)
                        _coconut_match_check_0 = False  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #42 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_3  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #42 (line in Coconut source)
                    if (_coconut.isinstance)(xs, list) or _is_plain_tuple(xs):  #42 (line in Coconut source)

                        return ("[" + ",".join(map(render, xs)) + "]")  #43 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut_match_check_0 = False  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)

                    return _coconut_tail_call_of(encode(x).decode)("utf-8")  #45 (line in Coconut source)



            if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def render', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)
            return None  #33 (line in Coconut source)

    _coconut_recursive_func_0 = render  #33 (line in Coconut source)



class JSFunction(_coconut.NamedTuple("JSFunction", [("macro", 'str'), ("arguments", '_coconut.typing.Sequence[T.Any]')])):  #48 (line in Coconut source)
    """
    data JSFunction a
    -- a call of something in the browser, from ffi. What type its result has
    --  is an argument of callFunction here
    """  #53 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('macro', 'arguments')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        macro: str  #48 (line in Coconut source)
        arguments: _coconut.typing.Sequence[T.Any]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (macro, arguments,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('macro', 'arguments'))  #48 (line in Coconut source)

def ffi(macro: str, *args: T.Any) -> JSFunction:  #56 (line in Coconut source)
    """
    ffi :: FFI a => String -> a
    -- code in which %1, %2, ... stand for the arguments, and %% for a percent sign
    """  #60 (line in Coconut source)
    return JSFunction(macro, args)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ffi)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def toCode(func: JSFunction) -> str:  #64 (line in Coconut source)
    """
    toCode :: JSFunction a -> IO String
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)(  #68 (line in Coconut source)
        r"%(%|[1-9])",  #69 (line in Coconut source)
        (lambda found: _argument(func, found[1])),  #70 (line in Coconut source)
        func.macro)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toCode)  #64 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _argument(func: JSFunction, which: str) -> str:  #75 (line in Coconut source)

        if which == "%":  #77 (line in Coconut source)
            return "%"  #77 (line in Coconut source)
        if int(which) <= len(func.arguments):  #78 (line in Coconut source)
            return render(  #78 (line in Coconut source)
                func.arguments[int(which) - 1])  #79 (line in Coconut source)
        raise ValueError(f"Foreign.JavaScript.ffi: too few arguments for {func.macro!r}")  #82 (line in Coconut source)


else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 func, which', {"func": 'JSFunction', "which": 'str', "return": 'str'})  #75 (line in Coconut source)
    def _argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_1:  #77 (line in Coconut source)
            if _coconut_match_args_len == 2:  #77 (line in Coconut source)
                if _coconut_match_args[1] == "%":  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_1 = True  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)

                return "%"  #77 (line in Coconut source)

        if not _coconut_match_check_1:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("which" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("which")  #78 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5  #78 (line in Coconut source)
                _coconut_match_set_name_which = _coconut_match_temp_6  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                func = _coconut_match_set_name_func  #78 (line in Coconut source)
                which = _coconut_match_set_name_which  #78 (line in Coconut source)
                if int(which) <= len(func.arguments):  #78 (line in Coconut source)

                    return _coconut_tail_call_of(render)(  #78 (line in Coconut source)
                        func.arguments[int(which) - 1])  #79 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_1 = False  #78 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                func = _coconut_match_set_name_func  #81 (line in Coconut source)

                raise ValueError(f"Foreign.JavaScript.ffi: too few arguments for {func.macro!r}")  #82 (line in Coconut source)



        if _coconut_match_check_1 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _argument', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




def _is_objects(tp: T.Any) -> bool:  #85 (line in Coconut source)
    """Whether a type is one of sequences of JSObjects."""  #86 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #88 (line in Coconut source)


    return (_coconut.isinstance)(_coconut_where_origin_0, type) and _coconut_where_origin_0 is not tuple and list(_coconut_where_args_0) == [JSObject,]  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_objects)  #85 (line in Coconut source)


def _is_unit(tp: T.Any) -> bool:  #91 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #93 (line in Coconut source)


    return tp in (None, type(None)) or (_coconut_where_origin_1 is tuple and tuple(_coconut_where_args_1) in ((), ((),)))  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #91 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def wrapCode(tp: T.Any, code: str) -> str:  #96 (line in Coconut source)
    """The code whose result can be sent as JSON, for a value of type tp."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_wrap)(unalias(tp), code)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapCode)  #96 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    def _wrap(tp: T.Any, code: str) -> str:  #101 (line in Coconut source)

        _coconut_case_tp_0 = tp  #103 (line in Coconut source)
        if _coconut_case_tp_0 is JSObject:  #103 (line in Coconut source)
            return f"Haskell.getStablePtr({code})"  #103 (line in Coconut source)
        _coconut_case_tp_1 = tp  #104 (line in Coconut source)
        if _coconut_case_tp_1 is str:  #104 (line in Coconut source)
            return f"({code}).toString()"  #104 (line in Coconut source)
        _coconut_case_tp_2 = tp  #105 (line in Coconut source)
        if _is_objects(_coconut_case_tp_2):  #105 (line in Coconut source)
            return f"Haskell.map(Haskell.getStablePtr, {code})"  #105 (line in Coconut source)
        return code  #106 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_match_params('0 tp, code', {"tp": 'T.Any', "code": 'str', "return": 'str'})  #101 (line in Coconut source)
    def _wrap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
        if not _coconut_match_check_2:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #103 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #103 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_8  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_2 = True  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #103 (line in Coconut source)
                code = _coconut_match_set_name_code  #103 (line in Coconut source)
                if tp is JSObject:  #103 (line in Coconut source)

                    return f"Haskell.getStablePtr({code})"  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_2 = False  #103 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #104 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #104 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #104 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_10  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #104 (line in Coconut source)
                code = _coconut_match_set_name_code  #104 (line in Coconut source)
                if tp is str:  #104 (line in Coconut source)

                    return f"({code}).toString()"  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_2 = False  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #105 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #105 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_11  #105 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_12  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #105 (line in Coconut source)
                code = _coconut_match_set_name_code  #105 (line in Coconut source)
                if _is_objects(tp):  #105 (line in Coconut source)

                    return f"Haskell.map(Haskell.getStablePtr, {code})"  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_2 = False  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #106 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_13  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                code = _coconut_match_set_name_code  #106 (line in Coconut source)

                return code  #106 (line in Coconut source)



        if _coconut_match_check_2 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wrap', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #109 (line in Coconut source)

def marshal(tp: TypeForm[_coconut_typevar_A_0], window: Window, value: T.Any) -> IO[_coconut_typevar_A_0]:  #109 (line in Coconut source)
    """The value of type tp that some JSON from the browser stands for."""  #110 (line in Coconut source)
    return T.cast(T.Any, _marshalled(unalias(tp), window, value))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(marshal)  #109 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _marshalled(tp: T.Any, window: Window, value: T.Any) -> IO[T.Any]:  #114 (line in Coconut source)

        _coconut_case_tp_3 = tp  #116 (line in Coconut source)
        _coconut_case_value_0 = value  #116 (line in Coconut source)
        if _coconut_case_tp_3 is JSObject:  #116 (line in Coconut source)
            return fromJSStablePtr(_coconut_case_value_0, window)  #116 (line in Coconut source)
        _coconut_case_tp_4 = tp  #117 (line in Coconut source)
        _coconut_case_value_1 = value  #117 (line in Coconut source)
        if _is_objects(_coconut_case_tp_4):  #117 (line in Coconut source)
            return mapM(  #117 (line in Coconut source)
                _coconut_complex_partial(fromJSStablePtr, {1: window}, 2, ()), list(_coconut_case_value_1))  #118 (line in Coconut source)
        _coconut_case_tp_5 = _coconut_sentinel  #120 (line in Coconut source)
        if _is_unit(_coconut_case_tp_5):  #120 (line in Coconut source)
            return IO.__pure__(())  #120 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #121 (line in Coconut source)
        _coconut_case_value_2 = value  #121 (line in Coconut source)
        if _coconut_case_tp_6 in (T.Any, object):  #121 (line in Coconut source)
            return IO.__pure__(_coconut_case_value_2)  #121 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #122 (line in Coconut source)
        return IO(lambda: _converted(_coconut_case_tp_7, value))  #122 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 tp, window, value', {"tp": 'T.Any', "window": 'Window', "value": 'T.Any', "return": 'IO[T.Any]'})  #114 (line in Coconut source)
    def _marshalled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_3:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #116 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("window")  #116 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #116 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_14  #116 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_15  #116 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_16  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #116 (line in Coconut source)
                window = _coconut_match_set_name_window  #116 (line in Coconut source)
                value = _coconut_match_set_name_value  #116 (line in Coconut source)
                if tp is JSObject:  #116 (line in Coconut source)

                    return _coconut_tail_call_of(fromJSStablePtr)(value, window)  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_3 = False  #116 (line in Coconut source)

        if not _coconut_match_check_3:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #117 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("window")  #117 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #117 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_17  #117 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_18  #117 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_19  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_3 = True  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #117 (line in Coconut source)
                window = _coconut_match_set_name_window  #117 (line in Coconut source)
                value = _coconut_match_set_name_value  #117 (line in Coconut source)
                if _is_objects(tp):  #117 (line in Coconut source)

                    return _coconut_tail_call_of(mapM)(_coconut_complex_partial(  #117 (line in Coconut source)
                        fromJSStablePtr, {1: window}, 2, ()), list(value))  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_3 = False  #117 (line in Coconut source)

        if not _coconut_match_check_3:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #120 (line in Coconut source)
                if _is_unit(tp):  #120 (line in Coconut source)

                    return _coconut_tail_call_of(IO.__pure__)(())  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_3 = False  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #121 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_20  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #121 (line in Coconut source)
                value = _coconut_match_set_name_value  #121 (line in Coconut source)
                if tp in (T.Any, object):  #121 (line in Coconut source)

                    return _coconut_tail_call_of(IO.__pure__)(value)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_3 = False  #121 (line in Coconut source)

        if not _coconut_match_check_3:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #122 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_21  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #122 (line in Coconut source)
                value = _coconut_match_set_name_value  #122 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: _converted(tp, value))  #122 (line in Coconut source)



        if _coconut_match_check_3 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _marshalled', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




def _converted(tp: T.Any, value: T.Any) -> T.Any:  #125 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, toJSON(value))  #126 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #127 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #127 (line in Coconut source)
        x = _coconut_sentinel  #127 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #127 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #127 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #127 (line in Coconut source)
            _coconut_case_match_check_0 = True  #127 (line in Coconut source)
    if _coconut_case_match_check_0:  #127 (line in Coconut source)
        x = _coconut_match_set_name_x  #127 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
        return x  #128 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #129 (line in Coconut source)
            msg = _coconut_sentinel  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #129 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #129 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_23[0]  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_0:  #129 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
            raise ValueError("Foreign.JavaScript: " + msg)  #130 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Error, 1)[0] or Error):  #126 (line in Coconut source)
                _coconut.match_already_handled()  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #126 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def fromJSStablePtr(value: T.Any, window: Window) -> IO[JSObject]:  #133 (line in Coconut source)
    """
    fromJSStablePtr :: Value -> Window -> IO JSObject
    -- the object with some coupon
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(lookup(str(value), window.wJSObjects).__bind__)(lambda found: (  #138 (line in Coconut source)
        IO.__pure__(T.cast(T.Any, found.x)) if (isinstance)(found, Just)  #139 (line in Coconut source)
        else newJSObjectFromCoupon(window, str(value))))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSStablePtr)  #133 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def newJSObjectFromCoupon(window: Window, coupon: Coupon) -> IO[JSObject]:  #144 (line in Coconut source)
    """
    newJSObjectFromCoupon :: Window -> Coupon -> IO JSObject
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: JSObject(coupon, JSPtr(coupon), window.wJSObjects)).__bind__)(lambda ptr: (  #148 (line in Coconut source)
        addFinalizer(ptr, IO(_coconut_partial(window.wUnused.append, coupon))).__fmap__(const(ptr))))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newJSObjectFromCoupon)  #144 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def newHandler(window: Window, handler: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], IO[T.Any]]) -> IO[HsEvent]:  #153 (line in Coconut source)
    """
    newHandler :: Window -> ([Value] -> IO ()) -> IO HsEvent
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(newCoupon(window.wEventHandlers).__fmap__)(lambda coupon: RemotePtr(  #157 (line in Coconut source)
        coupon, handler, window.wEventHandlers))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newHandler)  #153 (line in Coconut source)


def convertArguments(types: _coconut.typing.Sequence[T.Any]) -> str:  #162 (line in Coconut source)
    """
    convertArguments :: IsHandler a => a -> String
    -- code for an array of a function's arguments, which are of these types
    """  #166 (line in Coconut source)
    return "[" + ",".join(  #167 (line in Coconut source)
        [wrapCode(tp, f"arguments[{n}]") for n, tp in enumerate(types)]  #168 (line in Coconut source)
        ) + "]"  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertArguments)  #162 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def handle(  #172 (line in Coconut source)
    func: T.Any,  #173 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any],  #174 (line in Coconut source)
    window: Window,  #175 (line in Coconut source)
    args: _coconut.typing.Sequence[T.Any]  #176 (line in Coconut source)
    ) -> IO[T.Any]:  #177 (line in Coconut source)
    """
    handle :: IsHandler a => a -> Window -> [Value] -> IO ()
    -- run a function, or just an action if there are no types
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(mapM(lambda tp_x: marshal(tp_x[0], window, tp_x[1]), list(zip(types, args))).__bind__)(  #182 (line in Coconut source)
        lambda xs: func(*xs) if types else func)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #172 (line in Coconut source)


__all__ = [  #187 (line in Coconut source)
    "render",  #188 (line in Coconut source)
    "JSFunction",  #189 (line in Coconut source)
    "ffi",  #190 (line in Coconut source)
    "toCode",  #191 (line in Coconut source)
    "wrapCode",  #192 (line in Coconut source)
    "marshal",  #193 (line in Coconut source)
    "fromJSStablePtr",  #194 (line in Coconut source)
    "newJSObjectFromCoupon",  #195 (line in Coconut source)
    "newHandler",  #196 (line in Coconut source)
    "convertArguments",  #197 (line in Coconut source)
    "handle"]  #198 (line in Coconut source)
