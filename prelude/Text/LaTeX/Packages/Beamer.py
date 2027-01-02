#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dbcb416

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Beamer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Beamer (the HaTeX package): slides.

    documentclass([], beamer) <> usetheme(CambridgeUS()) <> document(
        frame(frametitle("One"), "Here comes ", alert([FromSlide(2)], "the point!")),
    )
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

from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import comm0  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import environment  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftListL  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MSymArg  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #24 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import renderCommas  #24 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #24 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #25 (line in Coconut source)


#: beamer :: ClassName
beamer = "beamer"  #29 (line in Coconut source)

#: frame, overprint :: LaTeXC l => l -> l
frame = environment("frame")  #32 (line in Coconut source)
overprint = environment("overprint")  #33 (line in Coconut source)

#: frametitle, framesubtitle :: LaTeXC l => l -> l
frametitle = command("frametitle")  #36 (line in Coconut source)
framesubtitle = command("framesubtitle")  #37 (line in Coconut source)

#: pause :: LaTeXC l => l -- what's after it is only on the next slides
pause = comm0("pause")  #40 (line in Coconut source)


class _coconut_union_OverlaySpec(_coconut.union_base):  #43 (line in Coconut source)
    """
    data OverlaySpec = OneSlide Int | FromSlide Int | ToSlide Int | FromToSlide Int Int
    -- on which slides of a frame something is
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OneSlide], _coconut.typing.Type[FromSlide], _coconut.typing.Type[ToSlide], _coconut.typing.Type[FromToSlide]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OverlaySpec]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('OneSlide', 'FromSlide', 'ToSlide', 'FromToSlide')  #43 (line in Coconut source)

    def __render__(self: OverlaySpec) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        _coconut_case_match_to_0 = self  #54 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #55 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #55 (line in Coconut source)
            n = _coconut.unmatched  #55 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, OneSlide):  #55 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is OneSlide and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, OneSlide, 'OneSlide', 1)  #55 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #55 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0[0]  #55 (line in Coconut source)
                _coconut_case_match_check_0 = True  #55 (line in Coconut source)
        if _coconut_case_match_check_0:  #55 (line in Coconut source)
            n = _coconut_match_set_name_n  #55 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
            return str(n)  #55 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #56 (line in Coconut source)
                n = _coconut.unmatched  #56 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FromSlide):  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FromSlide and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, FromSlide, 'FromSlide', 1)  #56 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #56 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1[0]  #56 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_case_match_check_0:  #56 (line in Coconut source)
                n = _coconut_match_set_name_n  #56 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
                return f"{n}-"  #56 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #57 (line in Coconut source)
                n = _coconut.unmatched  #57 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ToSlide):  #57 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ToSlide and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ToSlide, 'ToSlide', 1)  #57 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #57 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                n = _coconut_match_set_name_n  #57 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
                return f"-{n}"  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #58 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #58 (line in Coconut source)
                n = _coconut.unmatched  #58 (line in Coconut source)
                m = _coconut.unmatched  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, FromToSlide):  #58 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is FromToSlide and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, FromToSlide, 'FromToSlide', 2)  #58 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #58 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #58 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_3[1]  #58 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_case_match_check_0:  #58 (line in Coconut source)
                n = _coconut_match_set_name_n  #58 (line in Coconut source)
                m = _coconut_match_set_name_m  #58 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
                return f"{n}-{m}"  #58 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, OneSlide) or _coconut.isinstance(_coconut_case_match_to_0, FromSlide) or _coconut.isinstance(_coconut_case_match_to_0, ToSlide) or _coconut.isinstance(_coconut_case_match_to_0, FromToSlide):  #54 (line in Coconut source)
                    _coconut.match_already_handled()  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #54 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #54 (line in Coconut source)

        raise _coconut_MatchError('def __render__(self) -> str = match self:', _coconut_case_match_to_0)  #54 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OverlaySpec = _coconut.class_named(_coconut_py_str('OverlaySpec'))(_coconut_union_OverlaySpec)  #43 (line in Coconut source)
class OneSlide(_coconut_union_OverlaySpec, _coconut.NamedTuple("OneSlide", [("n", 'int')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('n',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        n: int  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #48 (line in Coconut source)
class FromSlide(_coconut_union_OverlaySpec, _coconut.NamedTuple("FromSlide", [("start", 'int')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('start',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        start: int  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #49 (line in Coconut source)
class ToSlide(_coconut_union_OverlaySpec, _coconut.NamedTuple("ToSlide", [("end", 'int')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('end',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        end: int  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (end,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('end',))  #50 (line in Coconut source)
class FromToSlide(_coconut_union_OverlaySpec, _coconut.NamedTuple("FromToSlide", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('start', 'end')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        start: int  #51 (line in Coconut source)
        end: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #51 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    OverlaySpec: _coconut.typing.TypeAlias = OneSlide | FromSlide | ToSlide | FromToSlide  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_OverlaySpec.__union_variants__ = (OneSlide, FromSlide, ToSlide, FromToSlide)  #43 (line in Coconut source)
    _coconut_union_OverlaySpec.__union__ = _coconut_union_OverlaySpec  #43 (line in Coconut source)
    OverlaySpec = _coconut_union_OverlaySpec  #43 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def _on(overlays: _coconut.typing.Iterable[OverlaySpec], name: str, ls: _coconut.typing.Sequence[Inside]) -> T.Any:  #61 (line in Coconut source)
    _coconut_where__overlay_0 = lambda xs: MSymArg(tuple(map(rendertex, xs)))  #64 (line in Coconut source)


    return _coconut_tail_call_of(liftL)(  #61 (line in Coconut source)
        lambda l: TeXComm(name, (_coconut_where__overlay_0(overlays), FixArg(l))), *ls)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #61 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut.typing.overload  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def alert(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #67 (line in Coconut source)
        """
    alert :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #67 (line in Coconut source)

        return _on(overlays, "alert", ls)  #73 (line in Coconut source)


    @_coconut.typing.overload  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def alert(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #67 (line in Coconut source)
        """
    alert :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #67 (line in Coconut source)

        return _on(overlays, "alert", ls)  #73 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def alert(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    alert :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #67 (line in Coconut source)
    def alert(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    alert :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #67 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #73 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #73 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_4  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #73 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #73 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "alert", ls)  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alert', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




if TYPE_CHECKING:  #76 (line in Coconut source)
    @_coconut.typing.overload  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def uncover(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #76 (line in Coconut source)
        """
    uncover :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #76 (line in Coconut source)

        return _on(overlays, "uncover", ls)  #82 (line in Coconut source)


    @_coconut.typing.overload  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def uncover(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #76 (line in Coconut source)
        """
    uncover :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #76 (line in Coconut source)

        return _on(overlays, "uncover", ls)  #82 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def uncover(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    uncover :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #76 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #76 (line in Coconut source)
    def uncover(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """
    uncover :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #76 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #82 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #82 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_5  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #82 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #82 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "uncover", ls)  #82 (line in Coconut source)



        if _coconut_match_check_1 is False:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def uncover', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)




if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def only(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #85 (line in Coconut source)
        """
    only :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #85 (line in Coconut source)

        return _on(overlays, "only", ls)  #91 (line in Coconut source)


    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def only(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #85 (line in Coconut source)
        """
    only :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #85 (line in Coconut source)

        return _on(overlays, "only", ls)  #91 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def only(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    only :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #85 (line in Coconut source)
    def only(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    only :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #85 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_2:  #91 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #91 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #91 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_6  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_2 = True  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #91 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #91 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "only", ls)  #91 (line in Coconut source)



        if _coconut_match_check_2 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def only', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def onslide(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #94 (line in Coconut source)
        """
    onslide :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #94 (line in Coconut source)

        return _on(overlays, "onslide", ls)  #100 (line in Coconut source)


    @_coconut.typing.overload  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def onslide(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #94 (line in Coconut source)
        """
    onslide :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #94 (line in Coconut source)

        return _on(overlays, "onslide", ls)  #100 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def onslide(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    onslide :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #94 (line in Coconut source)
    def onslide(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    onslide :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #94 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_3:  #100 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #100 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #100 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_7  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_3 = True  #100 (line in Coconut source)
            if _coconut_match_check_3:  #100 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #100 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #100 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "onslide", ls)  #100 (line in Coconut source)



        if _coconut_match_check_3 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onslide', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut.typing.overload  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def visible(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #103 (line in Coconut source)
        """
    visible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #103 (line in Coconut source)

        return _on(overlays, "visible", ls)  #109 (line in Coconut source)


    @_coconut.typing.overload  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def visible(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #103 (line in Coconut source)
        """
    visible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #103 (line in Coconut source)

        return _on(overlays, "visible", ls)  #109 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def visible(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    visible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #103 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #103 (line in Coconut source)
    def visible(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    visible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #103 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_4:  #109 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #109 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #109 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_8  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_4 = True  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #109 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #109 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "visible", ls)  #109 (line in Coconut source)



        if _coconut_match_check_4 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def visible', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




if TYPE_CHECKING:  #112 (line in Coconut source)
    @_coconut.typing.overload  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def invisible(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inline) -> LaTeX:  #112 (line in Coconut source)
        """
    invisible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #112 (line in Coconut source)

        return _on(overlays, "invisible", ls)  #118 (line in Coconut source)


    @_coconut.typing.overload  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def invisible(overlays: _coconut.typing.Iterable[OverlaySpec], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #112 (line in Coconut source)
        """
    invisible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #112 (line in Coconut source)

        return _on(overlays, "invisible", ls)  #118 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def invisible(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """
    invisible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #112 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    @_coconut_match_params('0 overlays, *ls')  #112 (line in Coconut source)
    def invisible(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """
    invisible :: LaTeXC l => [OverlaySpec] -> l -> l
    """  #112 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_5:  #118 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("overlays" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #118 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("overlays")  #118 (line in Coconut source)
                _coconut_match_set_name_overlays = _coconut_match_temp_9  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_5 = True  #118 (line in Coconut source)
            if _coconut_match_check_5:  #118 (line in Coconut source)
                overlays = _coconut_match_set_name_overlays  #118 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #118 (line in Coconut source)

                return _coconut_tail_call_of(_on)(overlays, "invisible", ls)  #118 (line in Coconut source)



        if _coconut_match_check_5 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def invisible', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #121 (line in Coconut source)
def beameritem(overlays: _coconut.typing.Iterable[OverlaySpec]) -> LaTeX:  #121 (line in Coconut source)
    """
    beameritem :: LaTeXC l => [OverlaySpec] -> l
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("item", (MSymArg(tuple(map(rendertex, overlays))),))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beameritem)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def beamercolor(overlays: _coconut.typing.Iterable[OverlaySpec]) -> LaTeX:  #128 (line in Coconut source)
    """
    beamercolor :: LaTeXC l => [OverlaySpec] -> l
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("color", (MSymArg(tuple(map(rendertex, overlays))),))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beamercolor)  #128 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def block(title: Inline, *ls: Inline) -> LaTeX:  #135 (line in Coconut source)
        """
    block :: LaTeXC l => l -> l -> l
    -- block(title, what's in it)
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
    @_coconut.typing.overload  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def block(title: Inside, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #135 (line in Coconut source)
        """
    block :: LaTeXC l => l -> l -> l
    -- block(title, what's in it)
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def block(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    block :: LaTeXC l => l -> l -> l
    -- block(title, what's in it)
    """  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 title, *ls')  #135 (line in Coconut source)
    def block(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """
    block :: LaTeXC l => l -> l -> l
    -- block(title, what's in it)
    """  #135 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_6:  #142 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("title" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #142 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("title")  #142 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_temp_10  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_6 = True  #142 (line in Coconut source)
            if _coconut_match_check_6:  #142 (line in Coconut source)
                title = _coconut_match_set_name_title  #142 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #142 (line in Coconut source)

                @_coconut_tco  #142 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #142 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_match_set_name_title = _coconut.unmatched  #142 (line in Coconut source)
                        _coconut_match_set_name_ls = _coconut.unmatched  #142 (line in Coconut source)
                        title = _coconut.unmatched  #142 (line in Coconut source)
                        ls = _coconut.unmatched  #142 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #142 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((title,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) >= 1)):  #142 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((title,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
                    _coconut_match_set_name_title = _coconut_match_temp_11[0]  #142 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.tuple(_coconut_match_temp_11)[1:]  #142 (line in Coconut source)
                    _coconut_match_set_name_ls = _coconut_match_temp_12  #142 (line in Coconut source)
                    if _coconut_match_kwargs:  #142 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((title,) + ls)', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
                    title = _coconut_match_set_name_title  #142 (line in Coconut source)
                    ls = _coconut_match_set_name_ls  #142 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #142 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((title,) + ls)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)
                    return _coconut_tail_call_of(TeXEnv)("block", (FixArg(title),), joined(ls))  #143 (line in Coconut source)

                return _coconut_tail_call_of(liftListL)((_coconut_lambda_0), (title, *ls))  #142 (line in Coconut source)



        if _coconut_match_check_6 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def block', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




class _coconut_union_CoverOption(_coconut.union_base):  #148 (line in Coconut source)
    """
    data CoverOption = Invisible | Transparent (Maybe Float) | Dynamic | HighlyDynamic
    -- how things that are covered look
    """  #152 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    if TYPE_CHECKING:  #148 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Invisible], _coconut.typing.Type[Transparent], _coconut.typing.Type[Dynamic], _coconut.typing.Type[HighlyDynamic]], ...]]'  #148 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CoverOption]]'  #148 (line in Coconut source)
    else:  #148 (line in Coconut source)
        _coconut_union_variants = ('Invisible', 'Transparent', 'Dynamic', 'HighlyDynamic')  #148 (line in Coconut source)

    @_coconut_tco  #159 (line in Coconut source)
    def __render__(self: CoverOption) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #159 (line in Coconut source)
        _coconut_case_match_to_1 = self  #159 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #160 (line in Coconut source)
            x = _coconut.unmatched  #160 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Transparent):  #160 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Transparent and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Transparent, 'Transparent', 1)  #160 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #160 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #160 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_1:  #160 (line in Coconut source)
            x = _coconut_match_set_name_x  #160 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
            return f"transparent={render(x)}"  #160 (line in Coconut source)
        return _coconut_tail_call_of(type(self).__name__.lower)()  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #148 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CoverOption = _coconut.class_named(_coconut_py_str('CoverOption'))(_coconut_union_CoverOption)  #148 (line in Coconut source)
class Invisible(_coconut_union_CoverOption, _coconut.collections.namedtuple("Invisible", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class Transparent(_coconut_union_CoverOption, _coconut.NamedTuple("Transparent", [("opaqueness", 'Maybe[float]')]), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('opaqueness',)  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        opaqueness: Maybe[float]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (opaqueness,) = _coconut.data_field_getters(1)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('opaqueness',))  #154 (line in Coconut source)
class Dynamic(_coconut_union_CoverOption, _coconut.collections.namedtuple("Dynamic", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class HighlyDynamic(_coconut_union_CoverOption, _coconut.collections.namedtuple("HighlyDynamic", ()), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ()  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    CoverOption: _coconut.typing.TypeAlias = Invisible | Transparent | Dynamic | HighlyDynamic  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    _coconut_union_CoverOption.__union_variants__ = (Invisible, Transparent, Dynamic, HighlyDynamic)  #148 (line in Coconut source)
    _coconut_union_CoverOption.__union__ = _coconut_union_CoverOption  #148 (line in Coconut source)
    CoverOption = _coconut_union_CoverOption  #148 (line in Coconut source)

class Opaqueness(_coconut.NamedTuple("Opaqueness", [("overlays", '_coconut.typing.Sequence[OverlaySpec]'), ("opaqueness", 'float')])):  #164 (line in Coconut source)
    """
    data Opaqueness = Opaqueness [OverlaySpec] Float
    """  #167 (line in Coconut source)


    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('overlays', 'opaqueness')  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        overlays: _coconut.typing.Sequence[OverlaySpec]  #164 (line in Coconut source)
        opaqueness: float  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (overlays, opaqueness,) = _coconut.data_field_getters(2)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('overlays', 'opaqueness'))  #164 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def setbeamercovered(options: _coconut.typing.Iterable[CoverOption]) -> LaTeX:  #170 (line in Coconut source)
    """
    setbeamercovered :: LaTeXC l => [CoverOption] -> l
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("setbeamercovered", (FixArg(TeXRaw(renderCommas(options))),))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setbeamercovered)  #170 (line in Coconut source)


class _coconut_union_Theme(_coconut.union_base):  #177 (line in Coconut source)
    """
    data Theme = AnnArbor | Antibes | ... | Boxes | Default | CustomTheme String
    """  #180 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnnArbor], _coconut.typing.Type[Antibes], _coconut.typing.Type[Bergen], _coconut.typing.Type[Berkeley], _coconut.typing.Type[Berlin], _coconut.typing.Type[Boadilla], _coconut.typing.Type[CambridgeUS], _coconut.typing.Type[Copenhagen], _coconut.typing.Type[Darmstadt], _coconut.typing.Type[Dresden], _coconut.typing.Type[Frankfurt], _coconut.typing.Type[Goettingen], _coconut.typing.Type[Hannover], _coconut.typing.Type[Ilmenau], _coconut.typing.Type[JuanLesPins], _coconut.typing.Type[Luebeck], _coconut.typing.Type[Madrid], _coconut.typing.Type[Malmoe], _coconut.typing.Type[Marburg], _coconut.typing.Type[Montpellier], _coconut.typing.Type[PaloAlto], _coconut.typing.Type[Pittsburgh], _coconut.typing.Type[Rochester], _coconut.typing.Type[Singapore], _coconut.typing.Type[Szeged], _coconut.typing.Type[Warsaw], _coconut.typing.Type[Boxes], _coconut.typing.Type[Default], _coconut.typing.Type[CustomTheme]], ...]]'  #177 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Theme]]'  #177 (line in Coconut source)
    else:  #177 (line in Coconut source)
        _coconut_union_variants = ('AnnArbor', 'Antibes', 'Bergen', 'Berkeley', 'Berlin', 'Boadilla', 'CambridgeUS', 'Copenhagen', 'Darmstadt', 'Dresden', 'Frankfurt', 'Goettingen', 'Hannover', 'Ilmenau', 'JuanLesPins', 'Luebeck', 'Madrid', 'Malmoe', 'Marburg', 'Montpellier', 'PaloAlto', 'Pittsburgh', 'Rochester', 'Singapore', 'Szeged', 'Warsaw', 'Boxes', 'Default', 'CustomTheme')  #177 (line in Coconut source)

    def __render__(self: Theme) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
        _coconut_case_match_to_2 = self  #212 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #213 (line in Coconut source)
            name = _coconut.unmatched  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, CustomTheme):  #213 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is CustomTheme and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, CustomTheme, 'CustomTheme', 1)  #213 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_16[0]  #213 (line in Coconut source)
                _coconut_case_match_check_2 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_2:  #213 (line in Coconut source)
            name = _coconut_match_set_name_name  #213 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #213 (line in Coconut source)
            return name  #213 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            assert not _coconut.isinstance(self, CustomTheme)  #214 (line in Coconut source)
        return type(self).__name__  #214 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #177 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Theme = _coconut.class_named(_coconut_py_str('Theme'))(_coconut_union_Theme)  #177 (line in Coconut source)
class AnnArbor(_coconut_union_Theme, _coconut.collections.namedtuple("AnnArbor", ()), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ()  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)

class Antibes(_coconut_union_Theme, _coconut.collections.namedtuple("Antibes", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

class Bergen(_coconut_union_Theme, _coconut.collections.namedtuple("Bergen", ()), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ()  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)

class Berkeley(_coconut_union_Theme, _coconut.collections.namedtuple("Berkeley", ()), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ()  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)

class Berlin(_coconut_union_Theme, _coconut.collections.namedtuple("Berlin", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class Boadilla(_coconut_union_Theme, _coconut.collections.namedtuple("Boadilla", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)

class CambridgeUS(_coconut_union_Theme, _coconut.collections.namedtuple("CambridgeUS", ()), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

class Copenhagen(_coconut_union_Theme, _coconut.collections.namedtuple("Copenhagen", ()), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)

class Darmstadt(_coconut_union_Theme, _coconut.collections.namedtuple("Darmstadt", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)

class Dresden(_coconut_union_Theme, _coconut.collections.namedtuple("Dresden", ()), _coconut.union_variant):  #190 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ()  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

class Frankfurt(_coconut_union_Theme, _coconut.collections.namedtuple("Frankfurt", ()), _coconut.union_variant):  #191 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ()  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)

class Goettingen(_coconut_union_Theme, _coconut.collections.namedtuple("Goettingen", ()), _coconut.union_variant):  #192 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ()  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

class Hannover(_coconut_union_Theme, _coconut.collections.namedtuple("Hannover", ()), _coconut.union_variant):  #193 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ()  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

class Ilmenau(_coconut_union_Theme, _coconut.collections.namedtuple("Ilmenau", ()), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ()  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

class JuanLesPins(_coconut_union_Theme, _coconut.collections.namedtuple("JuanLesPins", ()), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ()  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class Luebeck(_coconut_union_Theme, _coconut.collections.namedtuple("Luebeck", ()), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ()  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)

class Madrid(_coconut_union_Theme, _coconut.collections.namedtuple("Madrid", ()), _coconut.union_variant):  #197 (line in Coconut source)
    __slots__ = ()  #197 (line in Coconut source)
    _coconut_is_data = True  #197 (line in Coconut source)
    __match_args__ = ()  #197 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #197 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #197 (line in Coconut source)
    def __eq__(self, other):  #197 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #197 (line in Coconut source)
    def __hash__(self):  #197 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #197 (line in Coconut source)
    if not TYPE_CHECKING:  #197 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #197 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #197 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #197 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #197 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #197 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #197 (line in Coconut source)

class Malmoe(_coconut_union_Theme, _coconut.collections.namedtuple("Malmoe", ()), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ()  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)

class Marburg(_coconut_union_Theme, _coconut.collections.namedtuple("Marburg", ()), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)

class Montpellier(_coconut_union_Theme, _coconut.collections.namedtuple("Montpellier", ()), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ()  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)

class PaloAlto(_coconut_union_Theme, _coconut.collections.namedtuple("PaloAlto", ()), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ()  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

class Pittsburgh(_coconut_union_Theme, _coconut.collections.namedtuple("Pittsburgh", ()), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ()  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)

class Rochester(_coconut_union_Theme, _coconut.collections.namedtuple("Rochester", ()), _coconut.union_variant):  #203 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ()  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)

class Singapore(_coconut_union_Theme, _coconut.collections.namedtuple("Singapore", ()), _coconut.union_variant):  #204 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ()  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

class Szeged(_coconut_union_Theme, _coconut.collections.namedtuple("Szeged", ()), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ()  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)

class Warsaw(_coconut_union_Theme, _coconut.collections.namedtuple("Warsaw", ()), _coconut.union_variant):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ()  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)

class Boxes(_coconut_union_Theme, _coconut.collections.namedtuple("Boxes", ()), _coconut.union_variant):  #207 (line in Coconut source)
    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ()  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)

class Default(_coconut_union_Theme, _coconut.collections.namedtuple("Default", ()), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ()  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

class CustomTheme(_coconut_union_Theme, _coconut.NamedTuple("CustomTheme", [("name", 'str')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('name',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        name: str  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #209 (line in Coconut source)

if TYPE_CHECKING:  #177 (line in Coconut source)
    Theme: _coconut.typing.TypeAlias = AnnArbor | Antibes | Bergen | Berkeley | Berlin | Boadilla | CambridgeUS | Copenhagen | Darmstadt | Dresden | Frankfurt | Goettingen | Hannover | Ilmenau | JuanLesPins | Luebeck | Madrid | Malmoe | Marburg | Montpellier | PaloAlto | Pittsburgh | Rochester | Singapore | Szeged | Warsaw | Boxes | Default | CustomTheme  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    _coconut_union_Theme.__union_variants__ = (AnnArbor, Antibes, Bergen, Berkeley, Berlin, Boadilla, CambridgeUS, Copenhagen, Darmstadt, Dresden, Frankfurt, Goettingen, Hannover, Ilmenau, JuanLesPins, Luebeck, Madrid, Malmoe, Marburg, Montpellier, PaloAlto, Pittsburgh, Rochester, Singapore, Szeged, Warsaw, Boxes, Default, CustomTheme)  #177 (line in Coconut source)
    _coconut_union_Theme.__union__ = _coconut_union_Theme  #177 (line in Coconut source)
    Theme = _coconut_union_Theme  #177 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def usetheme(theme: Theme) -> LaTeX:  #217 (line in Coconut source)
    """
    usetheme :: LaTeXC l => Theme -> l
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("usetheme", (FixArg(rendertex(theme)),))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usetheme)  #217 (line in Coconut source)


__all__ = [  #224 (line in Coconut source)
    "alert",  #225 (line in Coconut source)
    "AnnArbor",  #226 (line in Coconut source)
    "Antibes",  #227 (line in Coconut source)
    "beamer",  #228 (line in Coconut source)
    "beamercolor",  #229 (line in Coconut source)
    "beameritem",  #230 (line in Coconut source)
    "Bergen",  #231 (line in Coconut source)
    "Berkeley",  #232 (line in Coconut source)
    "Berlin",  #233 (line in Coconut source)
    "block",  #234 (line in Coconut source)
    "Boadilla",  #235 (line in Coconut source)
    "Boxes",  #236 (line in Coconut source)
    "CambridgeUS",  #237 (line in Coconut source)
    "Copenhagen",  #238 (line in Coconut source)
    "CoverOption",  #239 (line in Coconut source)
    "CustomTheme",  #240 (line in Coconut source)
    "Darmstadt",  #241 (line in Coconut source)
    "Default",  #242 (line in Coconut source)
    "Dresden",  #243 (line in Coconut source)
    "Dynamic",  #244 (line in Coconut source)
    "frame",  #245 (line in Coconut source)
    "framesubtitle",  #246 (line in Coconut source)
    "frametitle",  #247 (line in Coconut source)
    "Frankfurt",  #248 (line in Coconut source)
    "FromSlide",  #249 (line in Coconut source)
    "FromToSlide",  #250 (line in Coconut source)
    "Goettingen",  #251 (line in Coconut source)
    "Hannover",  #252 (line in Coconut source)
    "HighlyDynamic",  #253 (line in Coconut source)
    "Ilmenau",  #254 (line in Coconut source)
    "Invisible",  #255 (line in Coconut source)
    "invisible",  #256 (line in Coconut source)
    "JuanLesPins",  #257 (line in Coconut source)
    "Luebeck",  #258 (line in Coconut source)
    "Madrid",  #259 (line in Coconut source)
    "Malmoe",  #260 (line in Coconut source)
    "Marburg",  #261 (line in Coconut source)
    "Montpellier",  #262 (line in Coconut source)
    "OneSlide",  #263 (line in Coconut source)
    "only",  #264 (line in Coconut source)
    "onslide",  #265 (line in Coconut source)
    "Opaqueness",  #266 (line in Coconut source)
    "OverlaySpec",  #267 (line in Coconut source)
    "overprint",  #268 (line in Coconut source)
    "PaloAlto",  #269 (line in Coconut source)
    "pause",  #270 (line in Coconut source)
    "Pittsburgh",  #271 (line in Coconut source)
    "Rochester",  #272 (line in Coconut source)
    "setbeamercovered",  #273 (line in Coconut source)
    "Singapore",  #274 (line in Coconut source)
    "Szeged",  #275 (line in Coconut source)
    "Theme",  #276 (line in Coconut source)
    "ToSlide",  #277 (line in Coconut source)
    "Transparent",  #278 (line in Coconut source)
    "uncover",  #279 (line in Coconut source)
    "usetheme",  #280 (line in Coconut source)
    "visible",  #281 (line in Coconut source)
    "Warsaw"]  #282 (line in Coconut source)
