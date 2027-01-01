#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe90d9d5c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Text.HTML.TagSoup.Render (from the tagsoup package): writing tags as HTML."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.Text.HTML.TagSoup.Entity import escapeXML  #5 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagComment  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #6 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #6 (line in Coconut source)
from prelude.Text.StringLike import castString  #14 (line in Coconut source)
from prelude.Text.StringLike import toString  #14 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #17 (line in Coconut source)

@_coconut_tco  #21 (line in Coconut source)
def escapeHTML(text: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #17 (line in Coconut source)
    """
    escapeHTML :: StringLike str => str -> str
    -- escapeHTML("a < b") == "a &lt; b"
    """  #21 (line in Coconut source)
    if (_coconut.isinstance)(text, str):  #22 (line in Coconut source)
        return _coconut_tail_call_of(escapeXML)(text)  #22 (line in Coconut source)
    return _coconut_tail_call_of(_in_str)(escapeXML, text)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeHTML)  #17 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def _in_str(func: _coconut.typing.Callable[[str], str], text: bytes) -> bytes:  #25 (line in Coconut source)
    return _coconut_tail_call_of((castString))(bytes,  #29 (line in Coconut source)
        (func)(  #28 (line in Coconut source)
        (toString)(text)))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_str)  #25 (line in Coconut source)


class RenderOptions(_coconut.NamedTuple("RenderOptions", [("optEscape", '_coconut.typing.Callable[[str], str]'), ("optMinimize", '_coconut.typing.Callable[[str], bool]'), ("optRawTag", '_coconut.typing.Callable[[str], bool]')])):  #33 (line in Coconut source)
    """
    data RenderOptions str = RenderOptions {
        optEscape :: str -> str,  -- what to do to text
        optMinimize :: str -> Bool,  -- which elements to write as <br /> if they're empty
        optRawTag :: str -> Bool  -- which elements' text isn't escaped
    }
    -- the functions are of strs, for tags with bytes too
    """  #45 (line in Coconut source)


    #: renderOptions :: StringLike str => RenderOptions str
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('optEscape', 'optMinimize', 'optRawTag')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        optEscape: _coconut.typing.Callable[[str], str]  #33 (line in Coconut source)
        optMinimize: _coconut.typing.Callable[[str], bool]  #33 (line in Coconut source)
        optRawTag: _coconut.typing.Callable[[str], bool]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optEscape, optMinimize, optRawTag,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        optEscape: _coconut.typing.Callable[[str], str]=escapeXML,  #34 (line in Coconut source)
        optMinimize: _coconut.typing.Callable[[str], bool]=(_coconut_complex_partial(_coconut.operator.eq, {1: "br"}, 2, ())),  #35 (line in Coconut source)
        optRawTag: _coconut.typing.Callable[[str], bool]=(_coconut_complex_partial(_coconut.operator.eq, {1: "script"}, 2, ()))):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (optEscape, optMinimize, optRawTag))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #33 (line in Coconut source)
        _field_defaults = {"optEscape": __new__.__defaults__[0], "optMinimize": __new__.__defaults__[1], "optRawTag": __new__.__defaults__[2]}  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optEscape', 'optMinimize', 'optRawTag'))  #33 (line in Coconut source)

renderOptions = RenderOptions()  #49 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    def _attribute(escape: _coconut.typing.Callable[[str], str], attribute: Attribute[str]) -> str:  #52 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #52 (line in Coconut source)
            if _coconut.isinstance(attribute, _coconut.tuple) and _coconut.len(attribute) == 2:  #52 (line in Coconut source)
                pass  #52 (line in Coconut source)
            else:  #52 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(attribute, attribute if not _coconut.isinstance(attribute, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #52 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #54 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and not _coconut.isinstance(attribute, (_coconut.str, _coconut.bytes)) and _coconut.len(attribute) == 2 and _coconut.bool():  #54 (line in Coconut source)
            _coconut_case_item_0 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut_case_item_0 == ""  #54 (line in Coconut source)
            _coconut_case_item_1 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut_case_item_1 == ""  #54 (line in Coconut source)
            return ' ""'  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #55 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and not _coconut.isinstance(attribute, (_coconut.str, _coconut.bytes)) and _coconut.len(attribute) == 2 and _coconut.bool():  #55 (line in Coconut source)
            _coconut_case_item_2 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            assert _coconut_case_item_2 == ""  #55 (line in Coconut source)
            _coconut_case_name_0 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            return " " + _coconut_case_name_0  #55 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #56 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and not _coconut.isinstance(attribute, (_coconut.str, _coconut.bytes)) and _coconut.len(attribute) == 2 and _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_item_3 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            assert _coconut_case_item_3 == ""  #56 (line in Coconut source)
            _coconut_case_value_0 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            return f' "{escape(_coconut_case_value_0)}"'  #56 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #57 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and not _coconut.isinstance(attribute, (_coconut.str, _coconut.bytes)) and _coconut.len(attribute) == 2:  #57 (line in Coconut source)
            _coconut_case_name_1 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            _coconut_case_value_1 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            return f' {_coconut_case_name_1}="{escape(_coconut_case_value_1)}"'  #57 (line in Coconut source)


        raise _coconut.NotImplementedError  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_match_params('2 escape, attribute', {"escape": '_coconut.typing.Callable[[str], str]', "attribute": 'Attribute[str]', "return": 'str'})  #52 (line in Coconut source)
    def _attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if not TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #54 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[0] == "") and (_coconut_match_temp_0[1] == ""):  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #54 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ("", ""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                    return ' ""'  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #55 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == ""):  #55 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    name = _coconut_match_set_name_name  #55 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (name, ""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    return " " + name  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escape" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                    _coconut_match_set_name_escape = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #56 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and (_coconut_match_temp_2[0] == ""):  #56 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2[1]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    escape = _coconut_match_set_name_escape  #56 (line in Coconut source)
                    value = _coconut_match_set_name_value  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(escape, ("", value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return f' "{escape(value)}"'  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("escape" not in _coconut_match_kwargs):  #57 (line in Coconut source)
                    _coconut_match_set_name_escape = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #57 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[1]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    escape = _coconut_match_set_name_escape  #57 (line in Coconut source)
                    name = _coconut_match_set_name_name  #57 (line in Coconut source)
                    value = _coconut_match_set_name_value  #57 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(escape, (name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                    return f' {name}="{escape(value)}"'  #57 (line in Coconut source)



        if _coconut_match_check_0 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _attribute', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




def _opened(options: RenderOptions, tag: TagOpen[str], end: str) -> str:  #60 (line in Coconut source)
    return "<" + tag.name + "".join(_coconut.map(_coconut_partial(_attribute, options.optEscape), tag.attributes)) + end  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #60 (line in Coconut source)


class _Rendering(_coconut.NamedTuple("_Rendering", [("waiting", '_coconut.typing.Optional[TagOpen[str]]'), ("raw", '_coconut.typing.Optional[str]')])):  #64 (line in Coconut source)
    """An empty element that might have to be minimized, and the element whose text isn't escaped."""  #65 (line in Coconut source)


    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('waiting', 'raw')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        waiting: _coconut.typing.Optional[TagOpen[str]]  #64 (line in Coconut source)
        raw: _coconut.typing.Optional[str]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (waiting, raw,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    def __new__(cls, waiting: _coconut.typing.Optional[TagOpen[str]]=None, raw: _coconut.typing.Optional[str]=None):  #64 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (waiting, raw))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #64 (line in Coconut source)
        _field_defaults = {"waiting": __new__.__defaults__[0], "raw": __new__.__defaults__[1]}  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('waiting', 'raw'))  #64 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    def _render(options: RenderOptions, state: _Rendering, tag: _coconut.typing.Optional[Tag[str]]) -> (_coconut.typing.Tuple[_Rendering, str]):  #68 (line in Coconut source)
        """The HTML of a tag (or of what's left at the end), given what came before it."""  #68 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TagComment, 'TagComment', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_item_4 = state  #71 (line in Coconut source)
        if _coconut.bool():  #71 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _Rendering)  #71 (line in Coconut source)
            waiting = _coconut_case_item_4.waiting  #71 (line in Coconut source)
            _coconut_case_raw_0 = _coconut_case_item_4.raw  #71 (line in Coconut source)
            _coconut_case_state_0 = _coconut_case_item_4  #71 (line in Coconut source)
            if waiting is not None:  #71 (line in Coconut source)
                if tag == TagClose(waiting.name):  #72 (line in Coconut source)
                    return (_Rendering(), _opened(options, waiting, " />"))  #73 (line in Coconut source)
                new_state, after = _render(options, _coconut_case_state_0._replace(waiting=None), tag)  #74 (line in Coconut source)
                return (new_state, _opened(options, waiting, ">") + after)  #75 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #76 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #76 (line in Coconut source)
            _coconut_case_tag_0 = tag  #76 (line in Coconut source)
            if state.raw is None and options.optMinimize(_coconut_case_name_2):  #77 (line in Coconut source)
                return (_Rendering(_coconut_case_tag_0), "")  #78 (line in Coconut source)
            if _coconut_case_name_2.startswith("?") and state.raw is None:  #79 (line in Coconut source)
                return (state, _opened(options, _coconut_case_tag_0, " ?>"))  #80 (line in Coconut source)
            _coconut_case_raw_1 = _coconut_case_name_2 if state.raw is None and options.optRawTag(_coconut_case_name_2) else state.raw  #81 (line in Coconut source)
            return (_Rendering(None, _coconut_case_raw_1), _opened(options, _coconut_case_tag_0, ">"))  #82 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #83 (line in Coconut source)
            _coconut_case_state_1 = _coconut_sentinel  #83 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #83 (line in Coconut source)
            return (_Rendering() if _coconut_case_name_3 == _coconut_case_state_1.raw else _coconut_case_state_1, f"</{_coconut_case_name_3}>")  #84 (line in Coconut source)
        if _coconut.isinstance(tag, TagText):  #86 (line in Coconut source)
            _coconut_case_state_2 = _coconut_sentinel  #86 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagText)(tag))[0]  #86 (line in Coconut source)
            return (_coconut_case_state_2, _coconut_case_text_0 if _coconut_case_state_2.raw is not None else options.optEscape(_coconut_case_text_0))  #87 (line in Coconut source)
        if _coconut.isinstance(tag, TagComment):  #89 (line in Coconut source)
            _coconut_case_state_3 = _coconut_sentinel  #89 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagComment)(tag))[0]  #89 (line in Coconut source)
            return (_coconut_case_state_3, f"<!--{_coconut_case_text_1.replace('-->', '-- >')}-->")  #89 (line in Coconut source)
        return (state, "")  #90 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_match_params('0 options, state, tag', {"options": 'RenderOptions', "state": '_Rendering', "tag": '_coconut.typing.Optional[Tag[str]]', "return": '(_coconut.typing.Tuple[_Rendering, str])'})  #68 (line in Coconut source)
    def _render(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """The HTML of a tag (or of what's left at the end), given what came before it."""  #68 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #71 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #71 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Rendering):  #71 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_4  #71 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Rendering and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Rendering, '_Rendering', 2)  #71 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_5  #71 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_6  #71 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_7[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                options = _coconut_match_set_name_options  #71 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #71 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #71 (line in Coconut source)
                state = _coconut_match_set_name_state  #71 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #71 (line in Coconut source)
                if waiting is not None:  #71 (line in Coconut source)

                    if tag == TagClose(waiting.name):  #72 (line in Coconut source)
                        return (_Rendering(), _opened(options, waiting, " />"))  #73 (line in Coconut source)
                    new_state, after = _render(options, state._replace(waiting=None), tag)  #74 (line in Coconut source)
                    return (new_state, _opened(options, waiting, ">") + after)  #75 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_1 = False  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tag" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #76 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #76 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tag")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)):  #76 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_8  #76 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_9  #76 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_10  #76 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #76 (line in Coconut source)
                        _coconut_match_check_1 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, TagOpen, 'TagOpen', 2, ())  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                options = _coconut_match_set_name_options  #76 (line in Coconut source)
                state = _coconut_match_set_name_state  #76 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #76 (line in Coconut source)
                name = _coconut_match_set_name_name  #76 (line in Coconut source)

                if state.raw is None and options.optMinimize(name):  #77 (line in Coconut source)
                    return (_Rendering(tag), "")  #78 (line in Coconut source)
                if name.startswith("?") and state.raw is None:  #79 (line in Coconut source)
                    return (state, _opened(options, tag, " ?>"))  #80 (line in Coconut source)
                raw = name if state.raw is None and options.optRawTag(name) else state.raw  #81 (line in Coconut source)
                return (_Rendering(None, raw), _opened(options, tag, ">"))  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #83 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose)):  #83 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, TagClose, 'TagClose', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                state = _coconut_match_set_name_state  #83 (line in Coconut source)
                name = _coconut_match_set_name_name  #83 (line in Coconut source)

                return (_Rendering() if name == state.raw else state, f"</{name}>")  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #86 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TagText if TYPE_CHECKING or _coconut_type(TagText) is _coconut_type else _coconut_checkable(TagText)):  #86 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, TagText, 'TagText', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_15[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #86 (line in Coconut source)
                        _coconut_match_check_1 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, TagText, 'TagText', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                options = _coconut_match_set_name_options  #86 (line in Coconut source)
                state = _coconut_match_set_name_state  #86 (line in Coconut source)
                text = _coconut_match_set_name_text  #86 (line in Coconut source)

                return (state, text if state.raw is not None else options.optEscape(text))  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, TagComment if TYPE_CHECKING or _coconut_type(TagComment) is _coconut_type else _coconut_checkable(TagComment)):  #89 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, TagComment, 'TagComment', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_17[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_1 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #89 (line in Coconut source)
                        _coconut_match_check_1 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, TagComment, 'TagComment', 1, ())  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                state = _coconut_match_set_name_state  #89 (line in Coconut source)
                text = _coconut_match_set_name_text  #89 (line in Coconut source)

                return (state, f"<!--{text.replace('-->', '-- >')}-->")  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                state = _coconut_match_set_name_state  #90 (line in Coconut source)

                return (state, "")  #90 (line in Coconut source)



        if not _coconut_match_check_1:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)




_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", 'str', 'bytes', infer_variance=True)  #93 (line in Coconut source)

def renderTagsOptions(options: RenderOptions, tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_1]]) -> _coconut_typevar_S_1:  #93 (line in Coconut source)
    """
    renderTagsOptions :: StringLike str => RenderOptions str -> [Tag str] -> str
    """  #96 (line in Coconut source)
    given = list(tags)  #97 (line in Coconut source)
    is_bytes = any(((_coconut.isinstance)(tag[0], bytes) for tag in given))  #98 (line in Coconut source)
    strs: T.Any = [tag.__fmap__(toString) for tag in given] if is_bytes else given  #99 (line in Coconut source)
    pieces = scan(  #100 (line in Coconut source)
        lambda at, tag: _render(options, at[0], tag), [*strs, None], (_Rendering(), ""))  #101 (line in Coconut source)
    html = "".join([piece for _, piece in pieces])  #103 (line in Coconut source)
    return T.cast(T.Any, castString(bytes, html) if is_bytes else html)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTagsOptions)  #93 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", 'str', 'bytes', infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def renderTags(tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_2]]) -> _coconut_typevar_S_2:  #107 (line in Coconut source)
    """
    renderTags :: StringLike str => [Tag str] -> str
    -- warnings and positions are left out
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(renderTagsOptions)(renderOptions, tags)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTags)  #107 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "escapeHTML",  #116 (line in Coconut source)
    "RenderOptions",  #117 (line in Coconut source)
    "renderOptions",  #118 (line in Coconut source)
    "renderTagsOptions",  #119 (line in Coconut source)
    "renderTags"]  #120 (line in Coconut source)
