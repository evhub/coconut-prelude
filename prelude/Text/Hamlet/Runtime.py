#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ee95cb5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Hamlet/Runtime.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Hamlet.Runtime (the shakespeare package): templates for a program's users
to write, such as a site's pages. They can use only the values that they're
given, which are text, HTML, bools, Maybes, and lists of those:

    @do async def page() -> IO[Html]:
        template = await readHamletTemplateFile(defaultHamletSettings, "page.hamlet")
        return renderHamletTemplate(template, {"name": toHamletData("Michael")})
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.instances import noInstance  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import error  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #17 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #18 (line in Coconut source)
from prelude.Text.Blaze.Internal import MarkupM  #19 (line in Coconut source)
from prelude.Text.Hamlet.Parse import defaultHamletSettings  #20 (line in Coconut source)
from prelude.Text.Hamlet.Parse import HamletSettings  #20 (line in Coconut source)
import prelude.Text.Hamlet.RT as RT  #21 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #22 (line in Coconut source)


class HamletTemplate(_coconut.NamedTuple("HamletTemplate", [("template", 'RT.HamletRT')])):  #25 (line in Coconut source)
    """
    newtype HamletTemplate = HamletTemplate HamletRT
    """  #28 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('template',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        template: RT.HamletRT  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (template,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('template',))  #25 (line in Coconut source)

class HamletData(_coconut.NamedTuple("HamletData", [("unHamletData", 'RT.HamletData')])):  #31 (line in Coconut source)
    """
    newtype HamletData = HamletData { unHamletData :: RT.HamletData Void }
    -- a value for a template
    """  #35 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('unHamletData',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        unHamletData: RT.HamletData  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unHamletData,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unHamletData',))  #31 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def toHamletData(x: T.Any) -> HamletData:  #38 (line in Coconut source)
        """
    toHamletData :: ToHamletData a => a -> HamletData
    """  #38 (line in Coconut source)

        if _coconut.isinstance(x, HamletData):  #43 (line in Coconut source)
            _coconut_case_x_0 = x  #43 (line in Coconut source)
            return _coconut_case_x_0  #43 (line in Coconut source)
        _coconut_case_x_1 = x  #44 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toHamletData__"):  #44 (line in Coconut source)
            return method(_coconut_case_x_1, "__toHamletData__")()  #44 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #45 (line in Coconut source)
            b = _coconut_sentinel  #45 (line in Coconut source)
            return HamletData(RT.HDBool(b))  #45 (line in Coconut source)
        if _coconut.isinstance(x, str):  #46 (line in Coconut source)
            s = _coconut_sentinel  #46 (line in Coconut source)
            return HamletData(RT.HDHtml(toHtml(s)))  #46 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #47 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #47 (line in Coconut source)
            html = _coconut_sentinel  #47 (line in Coconut source)
            return HamletData(RT.HDHtml(html))  #47 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #48 (line in Coconut source)
            mx = _coconut_sentinel  #48 (line in Coconut source)
            return HamletData(RT.HDMaybe(mx.__fmap__(_item)))  #48 (line in Coconut source)
        if _coconut.isinstance(x, list):  #49 (line in Coconut source)
            xs = _coconut_sentinel  #49 (line in Coconut source)
            return HamletData(RT.HDList([_item(x) for x in xs]))  #49 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #50 (line in Coconut source)
        return noInstance("ToHamletData", _coconut_case_x_2)  #50 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'HamletData'})  #38 (line in Coconut source)
    def toHamletData(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    toHamletData :: ToHamletData a => a -> HamletData
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, HamletData):  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #43 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is HamletData and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, HamletData, 'HamletData', 1)  #43 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                x = _coconut_match_set_name_x  #43 (line in Coconut source)

                return x  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                if (defines)(x, "__toHamletData__"):  #44 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toHamletData__"))()  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #45 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, bool):  #45 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_3  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                b = _coconut_match_set_name_b  #45 (line in Coconut source)

                return HamletData(RT.HDBool(b))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #46 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, str):  #46 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_4  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                s = _coconut_match_set_name_s  #46 (line in Coconut source)

                return HamletData(RT.HDHtml(toHtml(s)))  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #47 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, MarkupM):  #47 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_5  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                html = _coconut_match_set_name_html  #47 (line in Coconut source)

                return HamletData(RT.HDHtml(html))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("mx" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mx")  #48 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Maybe):  #48 (line in Coconut source)
                    _coconut_match_set_name_mx = _coconut_match_temp_6  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                mx = _coconut_match_set_name_mx  #48 (line in Coconut source)

                return HamletData(RT.HDMaybe(mx.__fmap__(_item)))  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #49 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, list):  #49 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #49 (line in Coconut source)

                return HamletData(RT.HDList([_item(x) for x in xs]))  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToHamletData", x)  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toHamletData', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




def _item(x: T.Any) -> RT.HamletMap:  #53 (line in Coconut source)
    return [([], toHamletData(x).unHamletData),]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def parseHamletTemplate(settings: HamletSettings, s: str) -> T.Any:  #56 (line in Coconut source)
    """
    parseHamletTemplate :: MonadThrow m => HamletSettings -> String -> m HamletTemplate
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(RT.parseHamletRT(settings, s).__fmap__)(HamletTemplate)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseHamletTemplate)  #56 (line in Coconut source)


@do  #63 (line in Coconut source)
@_coconut_lazy_annotated  #64 (line in Coconut source)
async def readHamletTemplateFile(  #64 (line in Coconut source)
    settings: HamletSettings,  #65 (line in Coconut source)
    path: str  #66 (line in Coconut source)
    ) -> T.Any:  #67 (line in Coconut source)
    """
    readHamletTemplateFile :: (MonadThrow m, MonadIO m) => HamletSettings -> FilePath -> m HamletTemplate
    """  #70 (line in Coconut source)
    s = await liftIO(IO(_coconut_partial(read_template, path)))  #71 (line in Coconut source)
    return parseHamletTemplate(settings, s)  #72 (line in Coconut source)



@_coconut_tco  #75 (line in Coconut source)
def renderHamletTemplate(  #75 (line in Coconut source)
    template: HamletTemplate,  #76 (line in Coconut source)
    names: T.Mapping[str, HamletData]  #77 (line in Coconut source)
    ) -> T.Any:  #78 (line in Coconut source)
    """
    renderHamletTemplate :: MonadThrow m => HamletTemplate -> Map Text HamletData -> m Html
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(RT.renderHamletRT_)(  #82 (line in Coconut source)
        True,  #83 (line in Coconut source)
        template.template,  #84 (line in Coconut source)
        [([name,], x.unHamletData) for name, x in names.items()],  #85 (line in Coconut source)
        lambda url, query: error("absurd"))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderHamletTemplate)  #75 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "HamletTemplate",  #91 (line in Coconut source)
    "HamletSettings",  #92 (line in Coconut source)
    "defaultHamletSettings",  #93 (line in Coconut source)
    "HamletData",  #94 (line in Coconut source)
    "toHamletData",  #95 (line in Coconut source)
    "parseHamletTemplate",  #96 (line in Coconut source)
    "readHamletTemplateFile",  #97 (line in Coconut source)
    "renderHamletTemplate"]  #98 (line in Coconut source)
