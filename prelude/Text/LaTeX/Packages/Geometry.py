#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4788d2f6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Geometry.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Geometry (the HaTeX package): the sizes of pages.

    applyGeometry([GPaper(A4()), GLandscape(True)])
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



from prelude.Text.LaTeX.Base.Commands import Paper  #7 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import PaperType  #7 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import renderCommas  #9 (line in Coconut source)


#: geometry :: PackageName
geometry = "geometry"  #13 (line in Coconut source)


class _coconut_union_GeometryOption(_coconut.union_base):  #16 (line in Coconut source)
    """
    data GeometryOption = GHeight Measure | GWidth Measure | GPaper PaperType | GCentered | GPaperHeight Measure
                        | GPaperWidth Measure | GLandscape Bool
    """  #20 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GHeight], _coconut.typing.Type[GWidth], _coconut.typing.Type[GPaper], _coconut.typing.Type[GCentered], _coconut.typing.Type[GPaperHeight], _coconut.typing.Type[GPaperWidth], _coconut.typing.Type[GLandscape]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GeometryOption]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('GHeight', 'GWidth', 'GPaper', 'GCentered', 'GPaperHeight', 'GPaperWidth', 'GLandscape')  #16 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    def __render__(self: GeometryOption) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        _coconut_case_match_to_0 = self  #30 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #31 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #31 (line in Coconut source)
            x = _coconut.unmatched  #31 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, GHeight):  #31 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GHeight and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GHeight, 'GHeight', 1)  #31 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #31 (line in Coconut source)
                _coconut_case_match_check_0 = True  #31 (line in Coconut source)
        if _coconut_case_match_check_0:  #31 (line in Coconut source)
            x = _coconut_match_set_name_x  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #31 (line in Coconut source)
            return "height=" + render(x)  #31 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #32 (line in Coconut source)
                x = _coconut.unmatched  #32 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GWidth):  #32 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GWidth and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GWidth, 'GWidth', 1)  #32 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #32 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_case_match_check_0:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #32 (line in Coconut source)
                return "width=" + render(x)  #32 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #33 (line in Coconut source)
                x = _coconut.unmatched  #33 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GPaper):  #33 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GPaper and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GPaper, 'GPaper', 1)  #33 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #33 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #33 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_case_match_check_0:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
                return _coconut_tail_call_of(render)(Paper(x))  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GCentered):  #34 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GCentered and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, GCentered, 'GCentered', 0)  #34 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #34 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
                return "centered"  #34 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #35 (line in Coconut source)
                x = _coconut.unmatched  #35 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GPaperHeight):  #35 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GPaperHeight and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GPaperHeight, 'GPaperHeight', 1)  #35 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #35 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_case_match_check_0:  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
                return "paperheight=" + render(x)  #35 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #36 (line in Coconut source)
            if TYPE_CHECKING:  #36 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #36 (line in Coconut source)
                x = _coconut.unmatched  #36 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GPaperWidth):  #36 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GPaperWidth and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GPaperWidth, 'GPaperWidth', 1)  #36 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_case_match_check_0:  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #36 (line in Coconut source)
                return "paperwidth=" + render(x)  #36 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #37 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #37 (line in Coconut source)
                x = _coconut.unmatched  #37 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, GLandscape):  #37 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is GLandscape and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, GLandscape, 'GLandscape', 1)  #37 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6[0]  #37 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #37 (line in Coconut source)
            if _coconut_case_match_check_0:  #37 (line in Coconut source)
                x = _coconut_match_set_name_x  #37 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #37 (line in Coconut source)
                return "landscape=" + render(x)  #37 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #30 (line in Coconut source)
            if TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, GHeight) or _coconut.isinstance(_coconut_case_match_to_0, GWidth) or _coconut.isinstance(_coconut_case_match_to_0, GPaper) or _coconut.isinstance(_coconut_case_match_to_0, GCentered) or _coconut.isinstance(_coconut_case_match_to_0, GPaperHeight) or _coconut.isinstance(_coconut_case_match_to_0, GPaperWidth) or _coconut.isinstance(_coconut_case_match_to_0, GLandscape):  #30 (line in Coconut source)
                    _coconut.match_already_handled()  #30 (line in Coconut source)
                else:  #30 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #30 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #30 (line in Coconut source)

        raise _coconut_MatchError('def __render__(self) -> str = match self:', _coconut_case_match_to_0)  #30 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GeometryOption = _coconut.class_named(_coconut_py_str('GeometryOption'))(_coconut_union_GeometryOption)  #16 (line in Coconut source)
class GHeight(_coconut_union_GeometryOption, _coconut.NamedTuple("GHeight", [("height", 'Measure')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('height',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        height: Measure  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height',))  #21 (line in Coconut source)
class GWidth(_coconut_union_GeometryOption, _coconut.NamedTuple("GWidth", [("width", 'Measure')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('width',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        width: Measure  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #22 (line in Coconut source)
class GPaper(_coconut_union_GeometryOption, _coconut.NamedTuple("GPaper", [("paper", 'PaperType')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('paper',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        paper: PaperType  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paper,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paper',))  #23 (line in Coconut source)
class GCentered(_coconut_union_GeometryOption, _coconut.collections.namedtuple("GCentered", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class GPaperHeight(_coconut_union_GeometryOption, _coconut.NamedTuple("GPaperHeight", [("height", 'Measure')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('height',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        height: Measure  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height',))  #25 (line in Coconut source)
class GPaperWidth(_coconut_union_GeometryOption, _coconut.NamedTuple("GPaperWidth", [("width", 'Measure')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('width',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        width: Measure  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #26 (line in Coconut source)
class GLandscape(_coconut_union_GeometryOption, _coconut.NamedTuple("GLandscape", [("landscape", 'bool')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('landscape',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        landscape: bool  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (landscape,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('landscape',))  #27 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    GeometryOption: _coconut.typing.TypeAlias = GHeight | GWidth | GPaper | GCentered | GPaperHeight | GPaperWidth | GLandscape  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_GeometryOption.__union_variants__ = (GHeight, GWidth, GPaper, GCentered, GPaperHeight, GPaperWidth, GLandscape)  #16 (line in Coconut source)
    _coconut_union_GeometryOption.__union__ = _coconut_union_GeometryOption  #16 (line in Coconut source)
    GeometryOption = _coconut_union_GeometryOption  #16 (line in Coconut source)

@_coconut_tco  #40 (line in Coconut source)
def applyGeometry(options: _coconut.typing.Iterable[GeometryOption]) -> LaTeX:  #40 (line in Coconut source)
    """
    applyGeometry :: LaTeXC l => [GeometryOption] -> l
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)("geometry", (FixArg(TeXRaw(renderCommas(options))),))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyGeometry)  #40 (line in Coconut source)


__all__ = [  #47 (line in Coconut source)
    "applyGeometry",  #48 (line in Coconut source)
    "GCentered",  #49 (line in Coconut source)
    "geometry",  #50 (line in Coconut source)
    "GeometryOption",  #51 (line in Coconut source)
    "GHeight",  #52 (line in Coconut source)
    "GLandscape",  #53 (line in Coconut source)
    "GPaper",  #54 (line in Coconut source)
    "GPaperHeight",  #55 (line in Coconut source)
    "GPaperWidth",  #56 (line in Coconut source)
    "GWidth"]  #57 (line in Coconut source)
