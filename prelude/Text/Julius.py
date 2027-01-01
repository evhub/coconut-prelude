#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ec88aac

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Text/Julius.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Julius (the shakespeare package): JavaScript templates.

    julius('''
        const user = #{name};
        fetch("@{ApiR}").then(show);
        ^{analytics}
    ''', locals(), globals())

A value is put in as a JavaScript literal (a str as a string with quotes around
it, which is also safe inside of a <script>), so there's no way to break out of
one. rawJS puts code in as it is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import noInstance  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
import prelude.Data.Aeson as _A  #19 (line in Coconut source)
from prelude.Data.Scientific import Fixed  #20 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #20 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #20 (line in Coconut source)
from prelude.Data.Scientific import Generic  #20 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #20 (line in Coconut source)
from prelude.Text.Shakespeare import defaultShakespeareSettings  #27 (line in Coconut source)
from prelude.Text.Shakespeare import Deref  #27 (line in Coconut source)
from prelude.Text.Shakespeare import RenderUrl  #27 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFile  #27 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFileReload  #27 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareFromString  #27 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareUsedIdentifiers  #27 (line in Coconut source)
from prelude.Text.Shakespeare import VarType  #27 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #37 (line in Coconut source)


class Javascript(_coconut.NamedTuple("Javascript", [("unJavascript", 'str')])):  #40 (line in Coconut source)
    """
    newtype Javascript = Javascript { unJavascript :: Builder }
    """  #43 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('unJavascript',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        unJavascript: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unJavascript,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    def __mappend__(self, other: Javascript) -> Javascript:  #45 (line in Coconut source)
        return Javascript(self.unJavascript + other.unJavascript)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> Javascript:  #49 (line in Coconut source)
        return Javascript("")  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unJavascript',))  #49 (line in Coconut source)

class RawJavascript(_coconut.NamedTuple("RawJavascript", [("code", 'str')])):  #52 (line in Coconut source)
    """
    newtype RawJavascript = RawJavascript Builder
    -- code to put into a template as it is
    """  #56 (line in Coconut source)


    #: type JavascriptUrl url = (url -> [(Text, Text)] -> Text) -> Javascript
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('code',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        code: str  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #52 (line in Coconut source)

_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    JavascriptUrl = _coconut.TypeAliasType("JavascriptUrl", '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_0]], Javascript]', type_params=(_coconut_typevar_U_0,))  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    JavascriptUrl = _coconut_type_alias('JavascriptUrl', '_coconut.typing.Callable[[RenderUrl[_coconut_typevar_U_0]], Javascript]', _coconut.globals(), None, None, (_coconut_typevar_U_0,))  #60 (line in Coconut source)



def renderJavascript(code: Javascript) -> str:  #63 (line in Coconut source)
    """
    renderJavascript :: Javascript -> TL.Text
    """  #66 (line in Coconut source)
    return code.unJavascript  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderJavascript)  #63 (line in Coconut source)


_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #70 (line in Coconut source)

def renderJavascriptUrl(render: RenderUrl[_coconut_typevar_U_1], template: JavascriptUrl[_coconut_typevar_U_1]) -> str:  #70 (line in Coconut source)
    """
    renderJavascriptUrl :: (url -> [(Text, Text)] -> Text) -> JavascriptUrl url -> TL.Text
    """  #73 (line in Coconut source)
    return template(render).unJavascript  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderJavascriptUrl)  #70 (line in Coconut source)


_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #77 (line in Coconut source)

def asJavascriptUrl(template: JavascriptUrl[_coconut_typevar_U_2]) -> JavascriptUrl[_coconut_typevar_U_2]:  #77 (line in Coconut source)
    """
    asJavascriptUrl :: JavascriptUrl url -> JavascriptUrl url
    """  #80 (line in Coconut source)
    return template  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asJavascriptUrl)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def toJavascript(x: T.Any) -> Javascript:  #84 (line in Coconut source)
        """
    toJavascript :: ToJavascript a => a -> Javascript
    """  #84 (line in Coconut source)

        _coconut_case_x_0 = x  #89 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toJavascript__"):  #89 (line in Coconut source)
            return method(_coconut_case_x_0, "__toJavascript__")()  #89 (line in Coconut source)
        if _coconut.isinstance(x, RawJavascript):  #90 (line in Coconut source)
            code = x.code  #90 (line in Coconut source)
            return Javascript(code)  #90 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #91 (line in Coconut source)
            b = _coconut_sentinel  #91 (line in Coconut source)
            return Javascript("true" if b else "false")  #91 (line in Coconut source)
        if _coconut.isinstance(x, str):  #92 (line in Coconut source)
            s = _coconut_sentinel  #92 (line in Coconut source)
            return Javascript(_string(s))  #92 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.Value, _coconut.typing.cast(_A.Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #93 (line in Coconut source)
            v = _coconut_sentinel  #93 (line in Coconut source)
            return Javascript(_literal(v))  #93 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #94 (line in Coconut source)
        return noInstance("ToJavascript", _coconut_case_x_1)  #94 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Javascript'})  #84 (line in Coconut source)
    def toJavascript(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    toJavascript :: ToJavascript a => a -> Javascript
    """  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                if (defines)(x, "__toJavascript__"):  #89 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toJavascript__"))()  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_0 = False  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, RawJavascript):  #90 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is RawJavascript and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, RawJavascript, 'RawJavascript', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_2[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                code = _coconut_match_set_name_code  #90 (line in Coconut source)

                return Javascript(code)  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #91 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, bool):  #91 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                b = _coconut_match_set_name_b  #91 (line in Coconut source)

                return Javascript("true" if b else "false")  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #92 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, str):  #92 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_4  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                s = _coconut_match_set_name_s  #92 (line in Coconut source)

                return Javascript(_string(s))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #93 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, _A.Value):  #93 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_5  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                v = _coconut_match_set_name_v  #93 (line in Coconut source)

                return Javascript(_literal(v))  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToJavascript", x)  #94 (line in Coconut source)



        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toJavascript', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def rawJS(x: T.Any) -> RawJavascript:  #97 (line in Coconut source)
        """
    rawJS :: RawJS a => a -> RawJavascript
    """  #97 (line in Coconut source)

        _coconut_case_x_2 = x  #102 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__rawJS__"):  #102 (line in Coconut source)
            return method(_coconut_case_x_2, "__rawJS__")()  #102 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #103 (line in Coconut source)
            b = _coconut_sentinel  #103 (line in Coconut source)
            return RawJavascript("true" if b else "false")  #103 (line in Coconut source)
        if _coconut.isinstance(x, str):  #104 (line in Coconut source)
            s = _coconut_sentinel  #104 (line in Coconut source)
            return RawJavascript(s)  #104 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #105 (line in Coconut source)
        return noInstance("RawJS", _coconut_case_x_3)  #105 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'RawJavascript'})  #97 (line in Coconut source)
    def rawJS(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    rawJS :: RawJS a => a -> RawJavascript
    """  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                if (defines)(x, "__rawJS__"):  #102 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__rawJS__"))()  #102 (line in Coconut source)
                else:  #102 (line in Coconut source)
                    _coconut_match_check_1 = False  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #103 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, bool):  #103 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_8  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                b = _coconut_match_set_name_b  #103 (line in Coconut source)

                return RawJavascript("true" if b else "false")  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #104 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_9, str):  #104 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_9  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                s = _coconut_match_set_name_s  #104 (line in Coconut source)

                return RawJavascript(s)  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("RawJS", x)  #105 (line in Coconut source)



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rawJS', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _literal(v: _A.Value) -> str:  #108 (line in Coconut source)
        """A JSON value, where strings are safe inside of HTML."""  #108 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #108 (line in Coconut source)
            if _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Null, 0)[0] or _A.Null) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Bool, 1)[0] or _A.Bool) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Number, 1)[0] or _A.Number) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.String, 1)[0] or _A.String) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Array, 1)[0] or _A.Array) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Object, 1)[0] or _A.Object):  #108 (line in Coconut source)
                pass  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                _coconut.match_must_be_total(v)  #108 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, _A.Null, '_A.Null', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.Bool, '_A.Bool', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.Number, '_A.Number', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.Object, '_A.Object', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.Null, _coconut.typing.cast(_A.Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #111 (line in Coconut source)
            return "null"  #111 (line in Coconut source)
        if _coconut.isinstance(v, _A.Bool):  #112 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(_A.Bool)(v))[0]  #112 (line in Coconut source)
            return "true" if b else "false"  #112 (line in Coconut source)
        if _coconut.isinstance(v, _A.Number):  #113 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(_A.Number)(v))[0]  #113 (line in Coconut source)
            return _number(n)  #113 (line in Coconut source)
        if _coconut.isinstance(v, _A.String):  #114 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #114 (line in Coconut source)
            return _string(s)  #114 (line in Coconut source)
        if _coconut.isinstance(v, _A.Array):  #115 (line in Coconut source)
            vs = _coconut.data_fields_tuple(_coconut.fields_of(_A.Array)(v))[0]  #115 (line in Coconut source)
            return "[" + ",".join(map(_literal, vs)) + "]"  #115 (line in Coconut source)
        if _coconut.isinstance(v, _A.Object):  #116 (line in Coconut source)
            kvs = _coconut.data_fields_tuple(_coconut.fields_of(_A.Object)(v))[0]  #116 (line in Coconut source)
            return "{" + ",".join([f"{_string(k)}:{_literal(v)}" for k, v in kvs.items()]) + "}"  #117 (line in Coconut source)


        raise _coconut.NotImplementedError  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'str'})  #108 (line in Coconut source)
    def _literal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """A JSON value, where strings are safe inside of HTML."""  #108 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_2:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _A.Null):  #111 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _A.Null, '_A.Null', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_2 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #111 (line in Coconut source)
                        _coconut_match_check_2 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, _A.Null, '_A.Null', 0, ())  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)

                return "null"  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _A.Bool):  #112 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _A.Bool, '_A.Bool', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_2 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #112 (line in Coconut source)
                        _coconut_match_check_2 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, _A.Bool, '_A.Bool', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                b = _coconut_match_set_name_b  #112 (line in Coconut source)

                return "true" if b else "false"  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_15, _A.Number):  #113 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _A.Number, '_A.Number', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_2 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #113 (line in Coconut source)
                        _coconut_match_check_2 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, _A.Number, '_A.Number', 1, ())  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                n = _coconut_match_set_name_n  #113 (line in Coconut source)

                return _coconut_tail_call_of(_number)(n)  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_17, _A.String):  #114 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_18[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_2 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #114 (line in Coconut source)
                        _coconut_match_check_2 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, _A.String, '_A.String', 1, ())  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                s = _coconut_match_set_name_s  #114 (line in Coconut source)

                return _coconut_tail_call_of(_string)(s)  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #115 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_19, _A.Array):  #115 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_20[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_2 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #115 (line in Coconut source)
                        _coconut_match_check_2 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, _A.Array, '_A.Array', 1, ())  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #115 (line in Coconut source)

                return "[" + ",".join(map(_literal, vs)) + "]"  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_21, _A.Object):  #116 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, _A.Object, '_A.Object', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_kvs = _coconut_match_temp_22[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_2 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #116 (line in Coconut source)
                        _coconut_match_check_2 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, _A.Object, '_A.Object', 1, ())  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                kvs = _coconut_match_set_name_kvs  #116 (line in Coconut source)

                return "{" + ",".join([f"{_string(k)}:{_literal(v)}" for k, v in kvs.items()]) + "}"  #117 (line in Coconut source)



        if not _coconut_match_check_2:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _literal', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #108 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _number(n: _coconut.typing.Union[int, float, Scientific]) -> str:  #120 (line in Coconut source)

        if _coconut.isinstance(n, int):  #122 (line in Coconut source)
            _coconut_case_n_0 = n  #122 (line in Coconut source)
            return str(_coconut_case_n_0)  #122 (line in Coconut source)
        if _coconut.isinstance(n, float):  #123 (line in Coconut source)
            _coconut_case_x_4 = n  #123 (line in Coconut source)
            return _number(fromFloatDigits(_coconut_case_x_4))  #123 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_2):  #125 (line in Coconut source)
            _coconut_case_x_5 = n  #125 (line in Coconut source)
            return (formatScientific(Generic(), nothing, _coconut_case_x_5) if  #125 (line in Coconut source)
                _coconut_case_x_5.base10Exponent < 0  #126 (line in Coconut source)
                else formatScientific(Fixed(), Just(0), _coconut_case_x_5))  #127 (line in Coconut source)


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'str'})  #120 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #120 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #120 (line in Coconut source)
        while True:  #120 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #120 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
            if not _coconut_match_check_3:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #122 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_23, int):  #122 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_23  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_3 = True  #122 (line in Coconut source)
                if _coconut_match_check_3:  #122 (line in Coconut source)
                    n = _coconut_match_set_name_n  #122 (line in Coconut source)

                    return str(n)  #122 (line in Coconut source)

            if not _coconut_match_check_3:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_24, float):  #123 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_3 = True  #123 (line in Coconut source)
                if _coconut_match_check_3:  #123 (line in Coconut source)
                    x = _coconut_match_set_name_x  #123 (line in Coconut source)

                    try:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = _number is _coconut_recursive_func_0  #123 (line in Coconut source)
                    except _coconut.NameError:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = False  #123 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #123 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(fromFloatDigits(x))  #123 (line in Coconut source)
                        continue  #123 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        return _coconut_tail_call_of(_number)(fromFloatDigits(x))  #123 (line in Coconut source)


            if not _coconut_match_check_3:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, Scientific):  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_3 = True  #124 (line in Coconut source)
                if _coconut_match_check_3:  #124 (line in Coconut source)
                    x = _coconut_match_set_name_x  #124 (line in Coconut source)

                    if x.base10Exponent < 0:  #126 (line in Coconut source)
                        return _coconut_tail_call_of(formatScientific)(Generic(), nothing, x)  #125 (line in Coconut source)
                    return _coconut_tail_call_of(formatScientific)(Fixed(), Just(0), x)  #127 (line in Coconut source)



            if _coconut_match_check_3 is False:  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _number', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
            return None  #120 (line in Coconut source)

    _coconut_recursive_func_0 = _number  #120 (line in Coconut source)



_ESCAPES = {ord(c): f"\\u{ord(c):04x}" for c in [*map(chr, range(0x20)), *"<>&"]} | {  #131 (line in Coconut source)
    ord('"'): '\\"',  #132 (line in Coconut source)
    ord("'"): "\\'",  #133 (line in Coconut source)
    ord("\\"): "\\\\",  #134 (line in Coconut source)
    ord("\n"): "\\n",  #135 (line in Coconut source)
    ord("\r"): "\\r",  #136 (line in Coconut source)
    ord("\t"): "\\t"}  #137 (line in Coconut source)


def _string(s: str) -> str:  #141 (line in Coconut source)
    return '"' + s.translate(_ESCAPES) + '"'  #141 (line in Coconut source)


#: javascriptSettings :: ShakespeareSettings
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #141 (line in Coconut source)


javascriptSettings = defaultShakespeareSettings._replace(  #145 (line in Coconut source)
    toBuilder=toJavascript, wrap=Javascript, unwrap=((lambda _coconut_obj: _coconut_obj.unJavascript) if TYPE_CHECKING else _coconut.operator.attrgetter("unJavascript")))  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def julius(  #150 (line in Coconut source)
    s: str, /,  #151 (line in Coconut source)
    *scopes: Scope,  #153 (line in Coconut source)
    **names: T.Any  #154 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #155 (line in Coconut source)
    """
    julius :: QuasiQuoter
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFromString)(javascriptSettings, s, *scopes, **names)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(julius)  #150 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def juliusFile(  #162 (line in Coconut source)
    path: str, /,  #163 (line in Coconut source)
    *scopes: Scope,  #165 (line in Coconut source)
    **names: T.Any  #166 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #167 (line in Coconut source)
    """
    juliusFile :: FilePath -> Q Exp
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFile)(javascriptSettings, path, *scopes, **names)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(juliusFile)  #162 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def juliusFileReload(  #174 (line in Coconut source)
    path: str, /,  #175 (line in Coconut source)
    *scopes: Scope,  #177 (line in Coconut source)
    **names: T.Any  #178 (line in Coconut source)
    ) -> JavascriptUrl[T.Any]:  #179 (line in Coconut source)
    """
    juliusFileReload :: FilePath -> Q Exp
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareFileReload)(javascriptSettings, path, *scopes, **names)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(juliusFileReload)  #174 (line in Coconut source)


js = julius  #186 (line in Coconut source)
jsFile = juliusFile  #187 (line in Coconut source)
jsFileReload = juliusFileReload  #188 (line in Coconut source)
juliusFileDebug = juliusFileReload  #189 (line in Coconut source)
jsFileDebug = juliusFileReload  #190 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def juliusUsedIdentifiers(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Deref, VarType])]:  #193 (line in Coconut source)
    """
    juliusUsedIdentifiers :: String -> [(Deref, VarType)]
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(shakespeareUsedIdentifiers)(defaultShakespeareSettings, s)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(juliusUsedIdentifiers)  #193 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "js",  #201 (line in Coconut source)
    "julius",  #202 (line in Coconut source)
    "juliusFile",  #203 (line in Coconut source)
    "jsFile",  #204 (line in Coconut source)
    "juliusFileDebug",  #205 (line in Coconut source)
    "jsFileDebug",  #206 (line in Coconut source)
    "juliusFileReload",  #207 (line in Coconut source)
    "jsFileReload",  #208 (line in Coconut source)
    "JavascriptUrl",  #209 (line in Coconut source)
    "Javascript",  #210 (line in Coconut source)
    "RawJavascript",  #211 (line in Coconut source)
    "toJavascript",  #212 (line in Coconut source)
    "rawJS",  #213 (line in Coconut source)
    "renderJavascript",  #214 (line in Coconut source)
    "renderJavascriptUrl",  #215 (line in Coconut source)
    "javascriptSettings",  #216 (line in Coconut source)
    "juliusUsedIdentifiers",  #217 (line in Coconut source)
    "asJavascriptUrl"]  #218 (line in Coconut source)
