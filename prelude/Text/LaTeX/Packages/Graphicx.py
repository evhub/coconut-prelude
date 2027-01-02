#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a32a01f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Graphicx.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Graphicx (the HaTeX package): images, and turning and
scaling things.

    includegraphics([IGWidth(Cm(5))], "cat.png")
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Maybe import maybe  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import command  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inside  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import raw  #12 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import liftL  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import MOptArg  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import OptArg  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #13 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #23 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import renderChars  #23 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #23 (line in Coconut source)
from prelude.Text.LaTeX.Base.Writer import LaTeXT  #24 (line in Coconut source)


#: graphicx :: PackageName
graphicx = "graphicx"  #28 (line in Coconut source)

#: dvips, dvipdfm, pdftex :: LaTeXC l => l -- its options
dvips = raw("dvips")  #31 (line in Coconut source)
dvipdfm = raw("dvipdfm")  #32 (line in Coconut source)
pdftex = raw("pdftex")  #33 (line in Coconut source)


class _coconut_union_IGOption(_coconut.union_base):  #36 (line in Coconut source)
    """
    data IGOption = IGWidth Measure | IGHeight Measure | KeepAspectRatio Bool | IGScale Float | IGAngle Int
                  | IGTrim Measure Measure Measure Measure | IGClip Bool | IGPage Int
    -- IGAngle is in degrees; IGTrim cuts that much off of the left, the bottom, the
    --  right, and the top, if there's IGClip(True) too; and IGPage is a PDF's page
    """  #42 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[IGWidth], _coconut.typing.Type[IGHeight], _coconut.typing.Type[KeepAspectRatio], _coconut.typing.Type[IGScale], _coconut.typing.Type[IGAngle], _coconut.typing.Type[IGTrim], _coconut.typing.Type[IGClip], _coconut.typing.Type[IGPage]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IGOption]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('IGWidth', 'IGHeight', 'KeepAspectRatio', 'IGScale', 'IGAngle', 'IGTrim', 'IGClip', 'IGPage')  #36 (line in Coconut source)

    def __render__(self: IGOption) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        _coconut_case_match_to_0 = self  #53 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #54 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #54 (line in Coconut source)
            x = _coconut.unmatched  #54 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IGWidth):  #54 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGWidth and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGWidth, 'IGWidth', 1)  #54 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #54 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #54 (line in Coconut source)
                _coconut_case_match_check_0 = True  #54 (line in Coconut source)
        if _coconut_case_match_check_0:  #54 (line in Coconut source)
            x = _coconut_match_set_name_x  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
            return "width=" + render(x)  #54 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #55 (line in Coconut source)
                x = _coconut.unmatched  #55 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGHeight):  #55 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGHeight and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGHeight, 'IGHeight', 1)  #55 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_case_match_check_0:  #55 (line in Coconut source)
                x = _coconut_match_set_name_x  #55 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #55 (line in Coconut source)
                return "height=" + render(x)  #55 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #56 (line in Coconut source)
                x = _coconut.unmatched  #56 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, KeepAspectRatio):  #56 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is KeepAspectRatio and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, KeepAspectRatio, 'KeepAspectRatio', 1)  #56 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #56 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_case_match_check_0:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
                return "keepaspectratio=" + render(x)  #56 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #57 (line in Coconut source)
                x = _coconut.unmatched  #57 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGScale):  #57 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGScale and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGScale, 'IGScale', 1)  #57 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
                return "scale=" + render(x)  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #58 (line in Coconut source)
                x = _coconut.unmatched  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGAngle):  #58 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGAngle and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGAngle, 'IGAngle', 1)  #58 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #58 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_case_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
                return "angle=" + render(x)  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
                _coconut_match_set_name_sides = _coconut.unmatched  #59 (line in Coconut source)
                sides = _coconut.unmatched  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGTrim):  #59 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, IGTrim, 'IGTrim', 0, star=True)  #59 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #59 (line in Coconut source)
                    _coconut_match_set_name_sides = _coconut_match_temp_5[0:]  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_case_match_check_0:  #59 (line in Coconut source)
                sides = _coconut_match_set_name_sides  #59 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
                return "trim=" + renderChars(" ", sides)  #59 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #60 (line in Coconut source)
                x = _coconut.unmatched  #60 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGClip):  #60 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGClip and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGClip, 'IGClip', 1)  #60 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6[0]  #60 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_case_match_check_0:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
                return "clip=" + render(x)  #60 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
            if TYPE_CHECKING:  #61 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #61 (line in Coconut source)
                x = _coconut.unmatched  #61 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, IGPage):  #61 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is IGPage and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, IGPage, 'IGPage', 1)  #61 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #61 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7[0]  #61 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_case_match_check_0:  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
                return "page=" + render(x)  #61 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, IGWidth) or _coconut.isinstance(_coconut_case_match_to_0, IGHeight) or _coconut.isinstance(_coconut_case_match_to_0, KeepAspectRatio) or _coconut.isinstance(_coconut_case_match_to_0, IGScale) or _coconut.isinstance(_coconut_case_match_to_0, IGAngle) or _coconut.isinstance(_coconut_case_match_to_0, IGTrim) or _coconut.isinstance(_coconut_case_match_to_0, IGClip) or _coconut.isinstance(_coconut_case_match_to_0, IGPage):  #53 (line in Coconut source)
                    _coconut.match_already_handled()  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #53 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #53 (line in Coconut source)

        raise _coconut_MatchError('def __render__(self) -> str = match self:', _coconut_case_match_to_0)  #53 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_IGOption = _coconut.class_named(_coconut_py_str('IGOption'))(_coconut_union_IGOption)  #36 (line in Coconut source)
class IGWidth(_coconut_union_IGOption, _coconut.NamedTuple("IGWidth", [("width", 'Measure')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('width',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        width: Measure  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #43 (line in Coconut source)
class IGHeight(_coconut_union_IGOption, _coconut.NamedTuple("IGHeight", [("height", 'Measure')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('height',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        height: Measure  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height',))  #44 (line in Coconut source)
class KeepAspectRatio(_coconut_union_IGOption, _coconut.NamedTuple("KeepAspectRatio", [("keep", 'bool')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('keep',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        keep: bool  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keep,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keep',))  #45 (line in Coconut source)
class IGScale(_coconut_union_IGOption, _coconut.NamedTuple("IGScale", [("scale", 'float')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('scale',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        scale: float  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scale,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scale',))  #46 (line in Coconut source)
class IGAngle(_coconut_union_IGOption, _coconut.NamedTuple("IGAngle", [("angle", 'int')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('angle',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        angle: int  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angle,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angle',))  #47 (line in Coconut source)
class IGTrim(_coconut_union_IGOption, _coconut.NamedTuple("IGTrim", [("left", 'Measure'), ("bottom", 'Measure'), ("right", 'Measure'), ("top", 'Measure')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('left', 'bottom', 'right', 'top')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        left: Measure  #48 (line in Coconut source)
        bottom: Measure  #48 (line in Coconut source)
        right: Measure  #48 (line in Coconut source)
        top: Measure  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, bottom, right, top,) = _coconut.data_field_getters(4)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'bottom', 'right', 'top'))  #48 (line in Coconut source)
class IGClip(_coconut_union_IGOption, _coconut.NamedTuple("IGClip", [("clip", 'bool')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('clip',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        clip: bool  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clip,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clip',))  #49 (line in Coconut source)
class IGPage(_coconut_union_IGOption, _coconut.NamedTuple("IGPage", [("page", 'int')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('page',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        page: int  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (page,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('page',))  #50 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    IGOption: _coconut.typing.TypeAlias = IGWidth | IGHeight | KeepAspectRatio | IGScale | IGAngle | IGTrim | IGClip | IGPage  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_IGOption.__union_variants__ = (IGWidth, IGHeight, KeepAspectRatio, IGScale, IGAngle, IGTrim, IGClip, IGPage)  #36 (line in Coconut source)
    _coconut_union_IGOption.__union__ = _coconut_union_IGOption  #36 (line in Coconut source)
    IGOption = _coconut_union_IGOption  #36 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def includegraphics(options: _coconut.typing.Iterable[IGOption], path: str) -> LaTeX:  #64 (line in Coconut source)
    """
    includegraphics :: LaTeXC l => [IGOption] -> FilePath -> l
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(  #68 (line in Coconut source)
        "includegraphics",  #69 (line in Coconut source)
        (MOptArg(tuple(map(rendertex, options))), FixArg(TeXRaw(path))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(includegraphics)  #64 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut.typing.overload  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def rotatebox(angle: float, *ls: Inline) -> LaTeX:  #74 (line in Coconut source)
        """
    rotatebox :: LaTeXC l => Float -> l -> l
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
    @_coconut.typing.overload  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def rotatebox(angle: float, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #74 (line in Coconut source)
        """
    rotatebox :: LaTeXC l => Float -> l -> l
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def rotatebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    rotatebox :: LaTeXC l => Float -> l -> l
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 angle, *ls')  #74 (line in Coconut source)
    def rotatebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    rotatebox :: LaTeXC l => Float -> l -> l
    """  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("angle" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[1:]  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("angle")  #80 (line in Coconut source)
                _coconut_match_set_name_angle = _coconut_match_temp_8  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                angle = _coconut_match_set_name_angle  #80 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #80 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #80 (line in Coconut source)
                    lambda l: TeXComm("rotatebox", (FixArg(rendertex(angle)), FixArg(l))), *ls)  #81 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rotatebox', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def scalebox(horizontal: float, vertical: Maybe[float], *ls: Inline) -> LaTeX:  #85 (line in Coconut source)
        """
    scalebox :: LaTeXC l => Float -> Maybe Float -> l -> l
    -- (HaTeX 3.23 makes this a \\rotatebox, which looks like a mistake)
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def scalebox(horizontal: float, vertical: Maybe[float], *ls: Inside) -> LaTeXT[T.Any, Unit]:  #85 (line in Coconut source)
        """
    scalebox :: LaTeXC l => Float -> Maybe Float -> l -> l
    -- (HaTeX 3.23 makes this a \\rotatebox, which looks like a mistake)
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def scalebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    scalebox :: LaTeXC l => Float -> Maybe Float -> l -> l
    -- (HaTeX 3.23 makes this a \\rotatebox, which looks like a mistake)
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 horizontal, vertical, *ls')  #85 (line in Coconut source)
    def scalebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    scalebox :: LaTeXC l => Float -> Maybe Float -> l -> l
    -- (HaTeX 3.23 makes this a \\rotatebox, which looks like a mistake)
    """  #85 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_1:  #92 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("horizontal" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("vertical" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #92 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("horizontal")  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("vertical")  #92 (line in Coconut source)
                _coconut_match_set_name_horizontal = _coconut_match_temp_9  #92 (line in Coconut source)
                _coconut_match_set_name_vertical = _coconut_match_temp_10  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                horizontal = _coconut_match_set_name_horizontal  #92 (line in Coconut source)
                vertical = _coconut_match_set_name_vertical  #92 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #92 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #92 (line in Coconut source)
                    lambda l: TeXComm(  #93 (line in Coconut source)
                        "scalebox", (  #94 (line in Coconut source)
                            FixArg(rendertex(horizontal)),  #96 (line in Coconut source)
                            *maybe((), lambda x: (OptArg(rendertex(x)),), vertical),  #97 (line in Coconut source)
                            FixArg(l))), *ls)  #98 (line in Coconut source)


        #: reflectbox :: LaTeXC l => l -> l

        if _coconut_match_check_1 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def scalebox', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




reflectbox = command("reflectbox")  #106 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def resizebox(width: Measure, height: Measure, *ls: Inline) -> LaTeX:  #109 (line in Coconut source)
        """
    resizebox :: LaTeXC l => Measure -> Measure -> l -> l
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
    @_coconut.typing.overload  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def resizebox(width: Measure, height: Measure, *ls: Inside) -> LaTeXT[T.Any, Unit]:  #109 (line in Coconut source)
        """
    resizebox :: LaTeXC l => Measure -> Measure -> l -> l
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def resizebox(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    resizebox :: LaTeXC l => Measure -> Measure -> l -> l
    """  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('0 width, height, *ls')  #109 (line in Coconut source)
    def resizebox(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    resizebox :: LaTeXC l => Measure -> Measure -> l -> l
    """  #109 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_2:  #115 (line in Coconut source)
            if _coconut_match_args_len >= 2 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("height" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_set_name_ls = _coconut_match_args[2:]  #115 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("width")  #115 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("height")  #115 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_temp_11  #115 (line in Coconut source)
                _coconut_match_set_name_height = _coconut_match_temp_12  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                width = _coconut_match_set_name_width  #115 (line in Coconut source)
                height = _coconut_match_set_name_height  #115 (line in Coconut source)
                ls = _coconut_match_set_name_ls  #115 (line in Coconut source)

                return _coconut_tail_call_of(liftL)(  #115 (line in Coconut source)
                    lambda l: TeXComm(  #116 (line in Coconut source)
                        "resizebox",  #117 (line in Coconut source)
                        (FixArg(rendertex(width)), FixArg(rendertex(height)), FixArg(l))), *ls)  #118 (line in Coconut source)



        if _coconut_match_check_2 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resizebox', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




__all__ = [  #124 (line in Coconut source)
    "dvipdfm",  #125 (line in Coconut source)
    "dvips",  #126 (line in Coconut source)
    "graphicx",  #127 (line in Coconut source)
    "IGAngle",  #128 (line in Coconut source)
    "IGClip",  #129 (line in Coconut source)
    "IGHeight",  #130 (line in Coconut source)
    "IGOption",  #131 (line in Coconut source)
    "IGPage",  #132 (line in Coconut source)
    "IGScale",  #133 (line in Coconut source)
    "IGTrim",  #134 (line in Coconut source)
    "IGWidth",  #135 (line in Coconut source)
    "includegraphics",  #136 (line in Coconut source)
    "KeepAspectRatio",  #137 (line in Coconut source)
    "pdftex",  #138 (line in Coconut source)
    "reflectbox",  #139 (line in Coconut source)
    "resizebox",  #140 (line in Coconut source)
    "rotatebox",  #141 (line in Coconut source)
    "scalebox"]  #142 (line in Coconut source)
