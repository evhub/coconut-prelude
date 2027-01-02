#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x884a6bc1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Hyperref.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Hyperref (the HaTeX package): links, and what a PDF
says about itself.

    usepackage([pdftitle("My life")], hyperref)
    href([], "https://example.org", "an example")
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Data.Maybe import maybe  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Command  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import raw  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MOptArg  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXArg  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #14 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #26 (line in Coconut source)
from prelude.Text.LaTeX.Base.Types import Label  #27 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #28 (line in Coconut source)


#: hyperref :: PackageName
hyperref = "hyperref"  #32 (line in Coconut source)


class _coconut_union_HRefOption(_coconut.union_base):  #35 (line in Coconut source)
    """
    data HRefOption = PDFRemoteStartView | PDFNewWindow | HRefPage Int
    """  #38 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PDFRemoteStartView], _coconut.typing.Type[PDFNewWindow], _coconut.typing.Type[HRefPage]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HRefOption]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('PDFRemoteStartView', 'PDFNewWindow', 'HRefPage')  #35 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __render__(self: HRefOption) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
        _coconut_case_match_to_0 = self  #44 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #45 (line in Coconut source)
            n = _coconut.unmatched  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HRefPage):  #45 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is HRefPage and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, HRefPage, 'HRefPage', 1)  #45 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #45 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0:  #45 (line in Coconut source)
            n = _coconut_match_set_name_n  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return f"page={n}"  #45 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            assert not _coconut.isinstance(self, HRefPage)  #46 (line in Coconut source)
        return _coconut_tail_call_of(type(self).__name__.lower)()  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HRefOption = _coconut.class_named(_coconut_py_str('HRefOption'))(_coconut_union_HRefOption)  #35 (line in Coconut source)
class PDFRemoteStartView(_coconut_union_HRefOption, _coconut.collections.namedtuple("PDFRemoteStartView", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class PDFNewWindow(_coconut_union_HRefOption, _coconut.collections.namedtuple("PDFNewWindow", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class HRefPage(_coconut_union_HRefOption, _coconut.NamedTuple("HRefPage", [("page", 'int')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('page',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        page: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (page,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('page',))  #41 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    HRefOption: _coconut.typing.TypeAlias = PDFRemoteStartView | PDFNewWindow | HRefPage  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_HRefOption.__union_variants__ = (PDFRemoteStartView, PDFNewWindow, HRefPage)  #35 (line in Coconut source)
    _coconut_union_HRefOption.__union__ = _coconut_union_HRefOption  #35 (line in Coconut source)
    HRefOption = _coconut_union_HRefOption  #35 (line in Coconut source)

class URL(_coconut.NamedTuple("URL", [("url", 'str')])):  #49 (line in Coconut source)
    """
    newtype URL = URL String
    """  #52 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('url',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        url: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    def __render__(self) -> str:  #53 (line in Coconut source)
        return self.url  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __fromString__(s: str) -> URL:  #56 (line in Coconut source)
        return URL(s)  #56 (line in Coconut source)


    #: createURL :: String -> URL

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #56 (line in Coconut source)

createURL = URL  #60 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def _address(u: _coconut.typing.Union[str, URL]) -> TeXArg:  #63 (line in Coconut source)

        if _coconut.isinstance(u, URL):  #65 (line in Coconut source)
            _coconut_case_u_0 = u  #65 (line in Coconut source)
            return FixArg(TeXRaw(_coconut_case_u_0.url))  #65 (line in Coconut source)
        return FixArg(TeXRaw(u))  #66 (line in Coconut source)


else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 u', {"u": '_coconut.typing.Union[str, URL]', "return": 'TeXArg'})  #63 (line in Coconut source)
    def _address(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #65 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, URL):  #65 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_1  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                u = _coconut_match_set_name_u  #65 (line in Coconut source)

                return _coconut_tail_call_of(FixArg)(TeXRaw(u.url))  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #66 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_2  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                u = _coconut_match_set_name_u  #66 (line in Coconut source)

                return _coconut_tail_call_of(FixArg)(TeXRaw(u))  #66 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _address', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut.typing.overload  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def href(options: _coconut.typing.Iterable[HRefOption], u: _coconut.typing.Union[str, URL], *ls: Inline) -> LaTeX:  #69 (line in Coconut source)
        """
    href :: LaTeXC l => [HRefOption] -> URL -> l -> l
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
    @_coconut.typing.overload  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def href(options: _coconut.typing.Iterable[HRefOption], u: _coconut.typing.Union[str, URL], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #69 (line in Coconut source)
        """
    href :: LaTeXC l => [HRefOption] -> URL -> l -> l
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def href(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    href :: LaTeXC l => [HRefOption] -> URL -> l -> l
    """  #69 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 options, u, *ls')  #69 (line in Coconut source)
    def href(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    href :: LaTeXC l => [HRefOption] -> URL -> l -> l
    """  #69 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("u" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #75 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("u")  #75 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_3  #75 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_4  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                options = _coconut_match_set_name_options  #75 (line in Coconut source)
                u = _coconut_match_set_name_u  #75 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #75 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #75 (line in Coconut source)
                    lambda l: TeXComm(  #76 (line in Coconut source)
                        "href", (MOptArg(tuple(map(rendertex, options))), _address(u), FixArg(l))),  #77 (line in Coconut source)
                    *ls)  #79 (line in Coconut source)



        if _coconut_match_check_1 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def href', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




@_coconut_tco  #83 (line in Coconut source)
def url(u: _coconut.typing.Union[str, URL]) -> LaTeX:  #83 (line in Coconut source)
    """
    url :: LaTeXC l => URL -> l
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("url", (_address(u),))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(url)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def nolinkurl(u: _coconut.typing.Union[str, URL]) -> LaTeX:  #90 (line in Coconut source)
    """
    nolinkurl :: LaTeXC l => URL -> l
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("nolinkurl", (_address(u),))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nolinkurl)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def hyperbaseurl(u: _coconut.typing.Union[str, URL]) -> LaTeX:  #97 (line in Coconut source)
    """
    hyperbaseurl :: LaTeXC l => URL -> l
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("hyperbaseurl", (_address(u),))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperbaseurl)  #97 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut.typing.overload  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def hyperimage(u: _coconut.typing.Union[str, URL], *ls: Inline) -> LaTeX:  #104 (line in Coconut source)
        """
    hyperimage :: LaTeXC l => URL -> l -> l
    """  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
    @_coconut.typing.overload  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def hyperimage(u: _coconut.typing.Union[str, URL], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #104 (line in Coconut source)
        """
    hyperimage :: LaTeXC l => URL -> l -> l
    """  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def hyperimage(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    hyperimage :: LaTeXC l => URL -> l -> l
    """  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 u, *ls')  #104 (line in Coconut source)
    def hyperimage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    hyperimage :: LaTeXC l => URL -> l -> l
    """  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #110 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_5  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                u = _coconut_match_set_name_u  #110 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #110 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(lambda l: TeXComm("hyperimage", (_address(u), FixArg(l))), *ls)  #110 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hyperimage', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




@_coconut_tco  #113 (line in Coconut source)
def _name_of(x: _coconut.typing.Union[str, Label]) -> TeXArg:  #113 (line in Coconut source)
    return _coconut_tail_call_of(FixArg)(  #113 (line in Coconut source)
        TeXRaw(x) if (_coconut.isinstance)(x, str) else rendertex(x))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_of)  #113 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def autoref(name: _coconut.typing.Union[str, Label]) -> LaTeX:  #118 (line in Coconut source)
    """
    autoref :: LaTeXC l => Label -> l
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("autoref", (_name_of(name),))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoref)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def nameref(name: _coconut.typing.Union[str, Label]) -> LaTeX:  #125 (line in Coconut source)
    """
    nameref :: LaTeXC l => Label -> l
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("nameref", (_name_of(name),))  #129 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameref)  #125 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def packageOption(name: str, *ls: Inline) -> LaTeX:  #135 (line in Coconut source)
        """
    packageOption :: LaTeXC l => Text -> l -> l
    """  #135 (line in Coconut source)

        return liftListL(joined, (raw(name + "={"), *ls, raw("}")))  #141 (line in Coconut source)


    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def packageOption(name: str, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #135 (line in Coconut source)
        """
    packageOption :: LaTeXC l => Text -> l -> l
    """  #135 (line in Coconut source)

        return liftListL(joined, (raw(name + "={"), *ls, raw("}")))  #141 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def packageOption(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    packageOption :: LaTeXC l => Text -> l -> l
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 name, *ls')  #135 (line in Coconut source)
    def packageOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    packageOption :: LaTeXC l => Text -> l -> l
    """  #135 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_3:  #141 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #141 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #141 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_6  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_3 = True  #141 (line in Coconut source)
            if _coconut_match_check_3:  #141 (line in Coconut source)
                name = _coconut_match_set_name_name  #141 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #141 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)(joined, (raw(name + "={"), *ls, raw("}")))  #141 (line in Coconut source)



        if _coconut_match_check_3 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def packageOption', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




def _option(name: str) -> Command:  #144 (line in Coconut source)
    return T.cast(Command, _coconut_partial(packageOption, name))  #144 (line in Coconut source)


#: pdftex :: LaTeXC l => l
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #144 (line in Coconut source)


pdftex = raw("pdftex")  #148 (line in Coconut source)

#: pdftitle, pdfauthor, ... :: LaTeXC l => l -> l
pdftitle = _option("pdftitle")  #151 (line in Coconut source)
pdfauthor = _option("pdfauthor")  #152 (line in Coconut source)
pdfsubject = _option("pdfsubject")  #153 (line in Coconut source)
pdfcreator = _option("pdfcreator")  #154 (line in Coconut source)
pdfproducer = _option("pdfproducer")  #155 (line in Coconut source)
pdfkeywords = _option("pdfkeywords")  #156 (line in Coconut source)
pdfstartpage = _option("pdfstartpage")  #157 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def pdftrapped(trapped: Maybe[bool]) -> LaTeX:  #160 (line in Coconut source)
    """
    pdftrapped :: LaTeXC l => Maybe Bool -> l
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(packageOption)("pdftrapped", maybe(TeXEmpty(), lambda x: raw(str(x)), trapped))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pdftrapped)  #160 (line in Coconut source)


class _coconut_union_PdfPageLayout(_coconut.union_base):  #167 (line in Coconut source)
    """
    data PdfPageLayout = SinglePage | OneColumn | TwoColumnLeft | TwoColumnRight | TwoPageLeft | TwoPageRight
    """  #170 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SinglePage], _coconut.typing.Type[OneColumn], _coconut.typing.Type[TwoColumnLeft], _coconut.typing.Type[TwoColumnRight], _coconut.typing.Type[TwoPageLeft], _coconut.typing.Type[TwoPageRight]], ...]]'  #167 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PdfPageLayout]]'  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        _coconut_union_variants = ('SinglePage', 'OneColumn', 'TwoColumnLeft', 'TwoColumnRight', 'TwoPageLeft', 'TwoPageRight')  #167 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PdfPageLayout = _coconut.class_named(_coconut_py_str('PdfPageLayout'))(_coconut_union_PdfPageLayout)  #167 (line in Coconut source)
class SinglePage(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("SinglePage", ()), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ()  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)

class OneColumn(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("OneColumn", ()), _coconut.union_variant):  #172 (line in Coconut source)
    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ()  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)

class TwoColumnLeft(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("TwoColumnLeft", ()), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ()  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)

class TwoColumnRight(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("TwoColumnRight", ()), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ()  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

class TwoPageLeft(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("TwoPageLeft", ()), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ()  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

class TwoPageRight(_coconut_union_PdfPageLayout, _coconut.collections.namedtuple("TwoPageRight", ()), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ()  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)



if TYPE_CHECKING:  #167 (line in Coconut source)
    PdfPageLayout: _coconut.typing.TypeAlias = SinglePage | OneColumn | TwoColumnLeft | TwoColumnRight | TwoPageLeft | TwoPageRight  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    _coconut_union_PdfPageLayout.__union_variants__ = (SinglePage, OneColumn, TwoColumnLeft, TwoColumnRight, TwoPageLeft, TwoPageRight)  #167 (line in Coconut source)
    _coconut_union_PdfPageLayout.__union__ = _coconut_union_PdfPageLayout  #167 (line in Coconut source)
    PdfPageLayout = _coconut_union_PdfPageLayout  #167 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def pdfpagelayout(layout: PdfPageLayout) -> LaTeX:  #179 (line in Coconut source)
    """
    pdfpagelayout :: LaTeXC l => PdfPageLayout -> l
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(packageOption)("pdfpagelayout", raw(type(layout).__name__))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pdfpagelayout)  #179 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "autoref",  #187 (line in Coconut source)
    "createURL",  #188 (line in Coconut source)
    "href",  #189 (line in Coconut source)
    "HRefOption",  #190 (line in Coconut source)
    "HRefPage",  #191 (line in Coconut source)
    "hyperbaseurl",  #192 (line in Coconut source)
    "hyperimage",  #193 (line in Coconut source)
    "hyperref",  #194 (line in Coconut source)
    "nameref",  #195 (line in Coconut source)
    "nolinkurl",  #196 (line in Coconut source)
    "OneColumn",  #197 (line in Coconut source)
    "packageOption",  #198 (line in Coconut source)
    "pdfauthor",  #199 (line in Coconut source)
    "pdfcreator",  #200 (line in Coconut source)
    "pdfkeywords",  #201 (line in Coconut source)
    "PDFNewWindow",  #202 (line in Coconut source)
    "pdfpagelayout",  #203 (line in Coconut source)
    "PdfPageLayout",  #204 (line in Coconut source)
    "pdfproducer",  #205 (line in Coconut source)
    "PDFRemoteStartView",  #206 (line in Coconut source)
    "pdfstartpage",  #207 (line in Coconut source)
    "pdfsubject",  #208 (line in Coconut source)
    "pdftex",  #209 (line in Coconut source)
    "pdftitle",  #210 (line in Coconut source)
    "pdftrapped",  #211 (line in Coconut source)
    "SinglePage",  #212 (line in Coconut source)
    "TwoColumnLeft",  #213 (line in Coconut source)
    "TwoColumnRight",  #214 (line in Coconut source)
    "TwoPageLeft",  #215 (line in Coconut source)
    "TwoPageRight",  #216 (line in Coconut source)
    "url",  #217 (line in Coconut source)
    "URL"]  #218 (line in Coconut source)
