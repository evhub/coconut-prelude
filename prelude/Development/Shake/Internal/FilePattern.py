#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe6b6566f

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/FilePattern.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.FilePattern: patterns of file names, where * is any
part of a name, and ** (or //) is any number of directories.

    "*.c" ?== "main.c"
    "src/**/*.c" ?== "src/a/b/main.c"
    filePattern("**/*.c", "src/main.c") == Just(["src/", "main"])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import functools as _functools  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.Development.Shake.FilePath import isPathSeparator  #17 (line in Coconut source)
from prelude.Development.Shake.FilePath import toStandard  #17 (line in Coconut source)
from prelude.Development.Shake.FilePath import _on_windows  #17 (line in Coconut source)




#: type FilePattern = String
if TYPE_CHECKING:  #25 (line in Coconut source)
    FilePattern = _coconut.TypeAliasType("FilePattern", 'str')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    FilePattern = _coconut_type_alias('FilePattern', 'str', _coconut.globals())  #25 (line in Coconut source)



class _coconut_union__Pat(_coconut.union_base):  #28 (line in Coconut source)
    """What a part of a pattern, between separators, matches."""  #29 (line in Coconut source)
# a part that's exactly this
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lit], _coconut.typing.Type[Star], _coconut.typing.Type[Skip], _coconut.typing.Type[Skip1], _coconut.typing.Type[Stars]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Pat]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Lit', 'Star', 'Skip', 'Skip1', 'Stars')  #28 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Pat'))(_coconut_union__Pat)  #28 (line in Coconut source)
class Lit(_coconut_union__Pat, _coconut.typing.NamedTuple("Lit", [("name", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #31 (line in Coconut source)
# any part (*)
class Star(_coconut_union__Pat, _coconut.collections.namedtuple("Star", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

# any number of parts (**), or at least one
class Skip(_coconut_union__Pat, _coconut.collections.namedtuple("Skip", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class Skip1(_coconut_union__Pat, _coconut.collections.namedtuple("Skip1", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

# a part with these before, between, and after things that can be anything
class Stars(_coconut_union__Pat, _coconut.typing.NamedTuple("Stars", [("before", 'str'), ("between", 'T.Tuple[str, ...]'), ("after", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('before', 'between', 'after')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        before: str  #38 (line in Coconut source)
        between: T.Tuple[str, ...]  #38 (line in Coconut source)
        after: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, between, after,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'between', 'after'))  #38 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    _Pat = Lit | Star | Skip | Skip1 | Stars  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union__Pat.__union_variants__ = (Lit, Star, Skip, Skip1, Stars)  #28 (line in Coconut source)
    _coconut_union__Pat.__union__ = _coconut_union__Pat  #28 (line in Coconut source)
    _Pat = _coconut_union__Pat  #28 (line in Coconut source)

def _parse_part(part: str) -> _Pat:  #41 (line in Coconut source)
    _coconut_case_match_to_0 = part.split("*")  #41 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #42 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #42 (line in Coconut source)
        name = _coconut_sentinel  #42 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #42 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_0[0]  #42 (line in Coconut source)
        _coconut_case_match_check_0 = True  #42 (line in Coconut source)
    if _coconut_case_match_check_0:  #42 (line in Coconut source)
        name = _coconut_match_set_name_name  #42 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #42 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [name] = Lit(name)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
        return Lit(name)  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "") and (_coconut_case_match_to_0[1] == ""):  #43 (line in Coconut source)
            _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #43 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["", ""] = Star()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            return Star()  #43 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #44 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_sentinel  #44 (line in Coconut source)
            _coconut_match_set_name_between = _coconut_sentinel  #44 (line in Coconut source)
            before = _coconut_sentinel  #44 (line in Coconut source)
            after = _coconut_sentinel  #44 (line in Coconut source)
            between = _coconut_sentinel  #44 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #44 (line in Coconut source)
            _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)  #44 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_0) >= 2:  #44 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_0[0]  #44 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_0[-1]  #44 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[1:-1]  #44 (line in Coconut source)
                _coconut_match_set_name_between = _coconut_match_temp_1  #44 (line in Coconut source)
                _coconut_case_match_check_0 = True  #44 (line in Coconut source)
        if _coconut_case_match_check_0:  #44 (line in Coconut source)
            before = _coconut_match_set_name_before  #44 (line in Coconut source)
            after = _coconut_match_set_name_after  #44 (line in Coconut source)
            between = _coconut_match_set_name_between  #44 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #44 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [before, *between, after] = Stars(before, tuple(between), after)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
            return Stars(before, tuple(between), after)  #44 (line in Coconut source)
    return Lit(part)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_part)  #41 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def _parse(after_part: bool, after_slash: bool, tokens: T.List[str]) -> T.Tuple[_Pat, ...]:  #48 (line in Coconut source)

        if _coconut.isinstance(tokens, _coconut.abc.Sequence) and _coconut.len(tokens) == 0:  #51 (line in Coconut source)
            return (Lit(""),) if after_slash else ()  #51 (line in Coconut source)
        if _coconut.isinstance(tokens, _coconut.abc.Sequence) and _coconut.len(tokens) >= 1 and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_item_0 = tokens[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            assert _coconut_case_item_0 == "**"  #52 (line in Coconut source)
            _coconut_case_tokens_0 = _coconut.list(tokens)[1:]  #52 (line in Coconut source)
            return (Skip(), *_parse(True, False, _coconut_case_tokens_0))  #52 (line in Coconut source)
        _coconut_case_item_1 = tokens  #53 (line in Coconut source)
        if _coconut.isinstance(after_part, _coconut.bool) and after_part is False and _coconut.bool():  #53 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #53 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 2  #53 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut_case_item_2 == "//"  #53 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            assert _coconut_case_item_3 == "/"  #53 (line in Coconut source)
            _coconut_case_tokens_1 = _coconut.list(_coconut_case_item_1)[2:]  #53 (line in Coconut source)
            return (Skip1(), *_parse(False, True, _coconut_case_tokens_1))  #53 (line in Coconut source)
        if _coconut.isinstance(tokens, _coconut.abc.Sequence) and _coconut.len(tokens) >= 1 and _coconut.bool():  #54 (line in Coconut source)
            _coconut_case_item_4 = tokens[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            assert _coconut_case_item_4 == "//"  #54 (line in Coconut source)
            _coconut_case_tokens_2 = _coconut.list(tokens)[1:]  #54 (line in Coconut source)
            return (Skip(), *_parse(after_part, False, _coconut_case_tokens_2))  #54 (line in Coconut source)
        _coconut_case_item_5 = tokens  #55 (line in Coconut source)
        if _coconut.isinstance(after_part, _coconut.bool) and after_part is True and _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #55 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #55 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            assert _coconut_case_item_6 == "/"  #55 (line in Coconut source)
            _coconut_case_tokens_3 = _coconut.list(_coconut_case_item_5)[1:]  #55 (line in Coconut source)
            return _parse(True, True, _coconut_case_tokens_3)  #55 (line in Coconut source)
        _coconut_case_item_7 = tokens  #56 (line in Coconut source)
        if _coconut.isinstance(after_part, _coconut.bool) and after_part is False and _coconut.bool():  #56 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #56 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 1  #56 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
            assert _coconut_case_item_8 == "/"  #56 (line in Coconut source)
            _coconut_case_tokens_4 = _coconut.list(_coconut_case_item_7)[1:]  #56 (line in Coconut source)
            return (Lit(""), *_parse(False, True, _coconut_case_tokens_4))  #56 (line in Coconut source)
        if _coconut.isinstance(tokens, _coconut.abc.Sequence) and _coconut.len(tokens) >= 1:  #57 (line in Coconut source)
            part = tokens[0]  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
            _coconut_case_tokens_5 = _coconut.list(tokens)[1:]  #57 (line in Coconut source)
            return (_parse_part(part), *_parse(True, False, _coconut_case_tokens_5))  #57 (line in Coconut source)


        raise _coconut.NotImplementedError  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    @_coconut_match_params('3 after_part, after_slash, tokens', {"after_part": 'bool', "after_slash": 'bool', "tokens": 'T.List[str]', "return": 'T.Tuple[_Pat, ...]'})  # after_part and after_slash are what came right before  #49 (line in Coconut source)
    def _parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #48 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #48 (line in Coconut source)
        while True:  #48 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            if not _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("after_slash" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                    _coconut_match_set_name_after_slash = _coconut_match_args[1]  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 0):  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    after_slash = _coconut_match_set_name_after_slash  #51 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return (Lit(""),) if after_slash else ()  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                if not TYPE_CHECKING:  #52 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 3 else -1  #52 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #52 (line in Coconut source)
                    if _coconut_match_args_len == 3:  #52 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[2]  #52 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) >= 1) and (_coconut_match_temp_3[0] == "**"):  #52 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut.list(_coconut_match_temp_3)[1:]  #52 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_4  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                    if _coconut_match_check_0:  #52 (line in Coconut source)
                        tokens = _coconut_match_set_name_tokens  #52 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #52 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                        return (Skip(), *_parse(True, False, tokens))  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 3:  #53 (line in Coconut source)
                    if _coconut_match_args[0] is False:  #53 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[2]  #53 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) >= 2) and (_coconut_match_temp_5[0] == "//") and (_coconut_match_temp_5[1] == "/"):  #53 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_5)[2:]  #53 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_6  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    tokens = _coconut_match_set_name_tokens  #53 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                    return (Skip1(), *_parse(False, True, tokens))  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #54 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("after_part" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                        _coconut_match_set_name_after_part = _coconut_match_args[0]  #54 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[2]  #54 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) >= 1) and (_coconut_match_temp_7[0] == "//"):  #54 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_7)[1:]  #54 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_8  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                    if _coconut_match_check_0:  #54 (line in Coconut source)
                        after_part = _coconut_match_set_name_after_part  #54 (line in Coconut source)
                        tokens = _coconut_match_set_name_tokens  #54 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #54 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                        return (Skip(), *_parse(after_part, False, tokens))  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                if _coconut_match_args_len == 3:  #55 (line in Coconut source)
                    if _coconut_match_args[0] is True:  #55 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[2]  #55 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) >= 1) and (_coconut_match_temp_9[0] == "/"):  #55 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut.list(_coconut_match_temp_9)[1:]  #55 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_10  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    tokens = _coconut_match_set_name_tokens  #55 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    try:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = _parse is _coconut_recursive_func_0  #55 (line in Coconut source)
                    except _coconut.NameError:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = False  #55 (line in Coconut source)
                    if _coconut_tre_check_0:  #55 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(True, True, tokens)  #55 (line in Coconut source)
                        continue  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        return _coconut_tail_call_of(_parse)(True, True, tokens)  #55 (line in Coconut source)


            if not _coconut_match_check_0:  #56 (line in Coconut source)
                if _coconut_match_args_len == 3:  #56 (line in Coconut source)
                    if _coconut_match_args[0] is False:  #56 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2]  #56 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) >= 1) and (_coconut_match_temp_11[0] == "/"):  #56 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_11)[1:]  #56 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_12  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    tokens = _coconut_match_set_name_tokens  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)

                    return (Lit(""), *_parse(False, True, tokens))  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #57 (line in Coconut source)
                    if _coconut_match_args_len == 3:  #57 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[2]  #57 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #57 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_13[0]  #57 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #57 (line in Coconut source)
                            _coconut_match_set_name_tokens = _coconut_match_temp_14  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                    if _coconut_match_check_0:  #57 (line in Coconut source)
                        part = _coconut_match_set_name_part  #57 (line in Coconut source)
                        tokens = _coconut_match_set_name_tokens  #57 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #57 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)

                        return (_parse_part(part), *_parse(True, False, tokens))  #57 (line in Coconut source)



            if _coconut_match_check_0 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _parse:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
            return None  #48 (line in Coconut source)

    _coconut_recursive_func_0 = _parse  #48 (line in Coconut source)



@_functools.lru_cache(maxsize=None)  #60 (line in Coconut source)
@_coconut_tco  #61 (line in Coconut source)
def _pattern(pattern: str) -> T.Tuple[_Pat, ...]:  #61 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(False, True, _re.findall("//|/|[^/]+", toStandard(pattern)))  #61 (line in Coconut source)


# Matching a pattern is up to a regular expression for a path with a separator
#  after every part, which has a group for each thing that a pattern can extract:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pattern)  #60 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    def _part_regex(pat: _Pat) -> str:  #68 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #68 (line in Coconut source)
            if _coconut.isinstance(pat, Lit) or _coconut.isinstance(pat, Star) or _coconut.isinstance(pat, Skip) or _coconut.isinstance(pat, Skip1) or _coconut.isinstance(pat, Stars):  #68 (line in Coconut source)
                pass  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                _coconut.match_must_be_total(pat)  #68 (line in Coconut source)
        if _coconut.isinstance(pat, Lit) and pat.name == ".":  #70 (line in Coconut source)
            return "(?:\\./)?"  #70 (line in Coconut source)
        if _coconut.isinstance(pat, Lit):  #71 (line in Coconut source)
            name = pat.name  #71 (line in Coconut source)
            return _re.escape(name) + "/"  #71 (line in Coconut source)
        if _coconut.isinstance(pat, Star):  #72 (line in Coconut source)
            return "([^/]*)/"  #72 (line in Coconut source)
        if _coconut.isinstance(pat, Skip):  #73 (line in Coconut source)
            return "((?:[^/]*/)*?)"  #73 (line in Coconut source)
        if _coconut.isinstance(pat, Skip1):  #74 (line in Coconut source)
            return "((?:[^/]*/)+?)"  #74 (line in Coconut source)
        if _coconut.isinstance(pat, Stars):  #75 (line in Coconut source)
            before = pat.before  #75 (line in Coconut source)
            between = pat.between  #75 (line in Coconut source)
            after = pat.after  #75 (line in Coconut source)
            return "([^/]*?)".join(map(_re.escape, (before, *between, after))) + "/"  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_match_params('1 pat', {"pat": '_Pat', "return": 'str'})  #68 (line in Coconut source)
    def _part_regex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Lit):  #70 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Lit and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Lit, 'Lit', 1)  #70 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == "."):  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)

                return "(?:\\./)?"  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            if _coconut_match_args_len == 1:  #71 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Lit):  #71 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Lit and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Lit, 'Lit', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_18[0]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                name = _coconut_match_set_name_name  #71 (line in Coconut source)

                return _re.escape(name) + "/"  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Star):  #72 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Star and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Star, 'Star', 0)  #72 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)

                return "([^/]*)/"  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Skip):  #73 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Skip and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, Skip, 'Skip', 0)  #73 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)

                return "((?:[^/]*/)*?)"  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Skip1):  #74 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Skip1 and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, Skip1, 'Skip1', 0)  #74 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)

                return "((?:[^/]*/)+?)"  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Stars):  #75 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Stars and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, Stars, 'Stars', 3)  #75 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_26[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_between = _coconut_match_temp_26[1]  #75 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_26[2]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                before = _coconut_match_set_name_before  #75 (line in Coconut source)
                between = _coconut_match_set_name_between  #75 (line in Coconut source)
                after = _coconut_match_set_name_after  #75 (line in Coconut source)

                return "([^/]*?)".join(map(_re.escape, (before, *between, after))) + "/"  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_regex:', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




@_functools.lru_cache(maxsize=None)  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
def _regex(pattern: str) -> _re.Pattern[str]:  #79 (line in Coconut source)
    return _coconut_tail_call_of((_re.compile))(  #83 (line in Coconut source)
        ("".join)(  #82 (line in Coconut source)
        (map)(_part_regex,  #81 (line in Coconut source)
        _pattern(pattern))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_regex)  #78 (line in Coconut source)


def _is_relative_pattern(pattern: str) -> bool:  #87 (line in Coconut source)
    return pattern == "**" or toStandard(pattern[:3]) == "**/"  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_relative_pattern)  #87 (line in Coconut source)


def _is_relative(path: str) -> bool:  #90 (line in Coconut source)
    return not (path[:1] and isPathSeparator(path[0]) or _on_windows and path[1:2] == ":")  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_relative)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _match(pattern: str, path: str) -> _coconut.typing.Optional[_re.Match[str]]:  #93 (line in Coconut source)
    if _is_relative_pattern(pattern) and not _is_relative(path):  #94 (line in Coconut source)
        return None  #93 (line in Coconut source)
    return _coconut_tail_call_of(_regex(pattern).fullmatch)(toStandard(path) + "/")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_match)  #93 (line in Coconut source)


def _coconut_op_U3f_U3d_U3d(pattern: str, path: str) -> bool:  #99 (line in Coconut source)
    """
    (?==) :: FilePattern -> FilePath -> Bool
    -- whether path matches pattern
    """  #103 (line in Coconut source)
    return _match(pattern, path) is not None  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3d_U3d)  #99 (line in Coconut source)


def matchesAny(patterns: _coconut.typing.Iterable[str], path: str) -> bool:  #107 (line in Coconut source)
    """
    (?==*) :: [FilePattern] -> FilePath -> Bool
    """  #110 (line in Coconut source)
    return any(((_coconut_op_U3f_U3d_U3d)(pattern, path) for pattern in patterns))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchesAny)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def filePattern(pattern: str, path: str) -> Maybe[T.List[str]]:  #114 (line in Coconut source)
    """
    filePattern :: FilePattern -> FilePath -> Maybe [String]
    -- what each * and ** in pattern stands for, if path matches
    """  #118 (line in Coconut source)
    if (found := _match(pattern, path)) is None:  #119 (line in Coconut source)
        return nothing  #119 (line in Coconut source)
    return _coconut_tail_call_of(Just)(list(found.groups()))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filePattern)  #114 (line in Coconut source)


def _coconut_op_U3c_U2f_U2f_U3e(a: str, b: str) -> str:  #122 (line in Coconut source)
    """
    (<//>) :: FilePattern -> FilePattern -> FilePattern
    -- b any number of directories under a
    """  #126 (line in Coconut source)
    return a.rstrip("/\\" if _on_windows else "/") + "//" + b.lstrip("/\\" if _on_windows else "/")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U2f_U3e)  #122 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    def _specials(pat: _Pat) -> T.Tuple[_Pat, ...]:  #130 (line in Coconut source)

        if _coconut.isinstance(pat, Lit):  #132 (line in Coconut source)
            return ()  #132 (line in Coconut source)
        if _coconut.isinstance(pat, Star):  #133 (line in Coconut source)
            return (Star(),)  #133 (line in Coconut source)
        if _coconut.isinstance(pat, Stars):  #134 (line in Coconut source)
            between = pat.between  #134 (line in Coconut source)
            return (Star(),) * (len(between) + 1)  #134 (line in Coconut source)
        return (Skip(),)  #135 (line in Coconut source)


else:  #130 (line in Coconut source)
    @_coconut_match_params('1 pat', {"pat": '_Pat', "return": 'T.Tuple[_Pat, ...]'})  #130 (line in Coconut source)
    def _specials(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        if not _coconut_match_check_2:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Lit):  #132 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Lit and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Lit, 'Lit', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)

                return ()  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Star):  #133 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Star and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, Star, 'Star', 0)  #133 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)

                return (Star(),)  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Stars):  #134 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Stars and _coconut.len(_coconut_match_temp_31) == 3 else _coconut_match_data_fields(_coconut_match_temp_31, Stars, 'Stars', 3)  #134 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_between = _coconut_match_temp_32[1]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                between = _coconut_match_set_name_between  #134 (line in Coconut source)

                return (Star(),) * (len(between) + 1)  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_2 = True  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)

                return (Skip(),)  #135 (line in Coconut source)



        if _coconut_match_check_2 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _specials:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




def _all_specials(pattern: str) -> T.Tuple[_Pat, ...]:  #138 (line in Coconut source)
    return ((tuple)(  #142 (line in Coconut source)
        (flatten)(  #141 (line in Coconut source)
        (map)(_specials,  #140 (line in Coconut source)
        _pattern(pattern)))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_specials)  #138 (line in Coconut source)


def simple(pattern: str) -> bool:  #146 (line in Coconut source)
    """
    simple :: FilePattern -> Bool
    -- whether pattern is just the name of a file
    """  #150 (line in Coconut source)
    return "*" not in pattern and "//" not in toStandard(pattern)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simple)  #146 (line in Coconut source)


def compatible(patterns: _coconut.typing.Sequence[str]) -> bool:  #154 (line in Coconut source)
    """
    compatible :: [FilePattern] -> Bool
    -- whether all of patterns have the same *s and **s, in the same order
    """  #158 (line in Coconut source)
    return len(set(map(_all_specials, patterns))) <= 1  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compatible)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def extract(pattern: str, path: str) -> T.List[str]:  #162 (line in Coconut source)
    """
    extract :: FilePattern -> FilePath -> [String]
    -- filePattern, for a path that has to match
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((orError))(filePattern(pattern, path), f"Pattern {pattern} does not match {path}")  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #162 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def orError(m: Maybe[_coconut_typevar_A_0], msg: str) -> _coconut_typevar_A_0:  #170 (line in Coconut source)
    _coconut_case_match_to_1 = m  #170 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #171 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #171 (line in Coconut source)
        x = _coconut_sentinel  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #171 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #171 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_33[0]  #171 (line in Coconut source)
            _coconut_case_match_check_1 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_1:  #171 (line in Coconut source)
        x = _coconut_match_set_name_x  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
        return x  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #172 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #172 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #172 (line in Coconut source)
                _coconut_case_match_check_1 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #172 (line in Coconut source)
            return _coconut_tail_call_of(error)(msg)  #172 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #170 (line in Coconut source)
                _coconut.match_already_handled()  #170 (line in Coconut source)
            else:  #170 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #170 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #170 (line in Coconut source)

    raise _coconut_MatchError('def orError[A](m: Maybe[A], msg: str) -> A = match m:', _coconut_case_match_to_1)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(orError)  #170 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _substitute(state: (_coconut.typing.Tuple[T.List[str], T.List[str]]), pat: _Pat) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #175 (line in Coconut source)

        _coconut_case_item_9 = state  #178 (line in Coconut source)
        if _coconut.isinstance(pat, Lit) and _coconut.bool():  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #178 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #178 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            _coconut_case_parts_0 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            name = pat.name  #178 (line in Coconut source)
            return (_coconut_case_left_0, _coconut_case_parts_0 + [name,])  #178 (line in Coconut source)
        _coconut_case_item_10 = state  #179 (line in Coconut source)
        if _coconut.isinstance(pat, Star) and _coconut.bool():  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #179 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #179 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #179 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) >= 1  #179 (line in Coconut source)
            part = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            _coconut_case_left_1 = _coconut.list(_coconut_case_item_11)[1:]  #179 (line in Coconut source)
            _coconut_case_parts_1 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            return (_coconut_case_left_1, _coconut_case_parts_1 + [part,])  #179 (line in Coconut source)
        _coconut_case_item_12 = state  #180 (line in Coconut source)
        if _coconut.isinstance(pat, Stars) and _coconut.bool():  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #180 (line in Coconut source)
            _coconut_case_names_0 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            _coconut_case_parts_2 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            before = pat.before  #180 (line in Coconut source)
            between = pat.between  #180 (line in Coconut source)
            after = pat.after  #180 (line in Coconut source)
            if len(_coconut_case_names_0) > len(between):  #180 (line in Coconut source)
                return (_coconut_case_names_0[len(between) + 1:], _coconut_case_parts_2 + [before + "".join(map((_coconut.operator.add), _coconut_case_names_0, (*between, after))),])  #181 (line in Coconut source)
        _coconut_case_item_13 = state  #182 (line in Coconut source)
        if _coconut.isinstance(pat, Skip) and _coconut.bool():  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #182 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #182 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #182 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) >= 1  #182 (line in Coconut source)
            _coconut_case_names_1 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            _coconut_case_left_2 = _coconut.list(_coconut_case_item_14)[1:]  #182 (line in Coconut source)
            _coconut_case_parts_3 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #182 (line in Coconut source)
            return (_coconut_case_left_2, _coconut_case_parts_3 + _coconut_case_names_1.split("/")[:-1])  #182 (line in Coconut source)
        _coconut_case_item_15 = state  #183 (line in Coconut source)
        if _coconut.isinstance(pat, Skip1) and _coconut.bool():  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence)  #183 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 2  #183 (line in Coconut source)
            _coconut_case_item_16 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #183 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) >= 1  #183 (line in Coconut source)
            _coconut_case_names_2 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            _coconut_case_left_3 = _coconut.list(_coconut_case_item_16)[1:]  #183 (line in Coconut source)
            _coconut_case_parts_4 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            return (_coconut_case_left_3, _coconut_case_parts_4 + _coconut_case_names_2.split("/")[:-1])  #183 (line in Coconut source)
        return error("Substitution failed: a pattern has more *s than there were matches")  #184 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('2 state, pat', {"state": '(_coconut.typing.Tuple[T.List[str], T.List[str]])', "pat": '_Pat', "return": '(_coconut.typing.Tuple[T.List[str], T.List[str]])'})  # (what's left to put in, and the parts so far)  #176 (line in Coconut source)
    def _substitute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_3:  #178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #178 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #178 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2) and (_coconut.isinstance(_coconut_match_temp_36, Lit)):  #178 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_35[0]  #178 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_35[1]  #178 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Lit and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, Lit, 'Lit', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_37[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
            if _coconut_match_check_3:  #178 (line in Coconut source)
                left = _coconut_match_set_name_left  #178 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #178 (line in Coconut source)
                name = _coconut_match_set_name_name  #178 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _substitute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                return (left, parts + [name,])  #178 (line in Coconut source)

        if not _coconut_match_check_3:  #179 (line in Coconut source)
            if not TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #179 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #179 (line in Coconut source)
                if _coconut_match_args_len == 2:  #179 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #179 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #179 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2) and (_coconut.isinstance(_coconut_match_temp_39, Star)):  #179 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[0]  #179 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_38[1]  #179 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Star and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, Star, 'Star', 0)  #179 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) >= 1) and (_coconut_match_temp_41 is not None):  #179 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_40[0]  #179 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.list(_coconut_match_temp_40)[1:]  #179 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_42  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_3 = True  #179 (line in Coconut source)
                if _coconut_match_check_3:  #179 (line in Coconut source)
                    part = _coconut_match_set_name_part  #179 (line in Coconut source)
                    left = _coconut_match_set_name_left  #179 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #179 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #179 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _substitute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

                    return (left, parts + [part,])  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #180 (line in Coconut source)
                if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #180 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #180 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2) and (_coconut.isinstance(_coconut_match_temp_44, Stars)):  #180 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_43[0]  #180 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_43[1]  #180 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Stars and _coconut.len(_coconut_match_temp_44) == 3 else _coconut_match_data_fields(_coconut_match_temp_44, Stars, 'Stars', 3)  #180 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #180 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_45[0]  #180 (line in Coconut source)
                            _coconut_match_set_name_between = _coconut_match_temp_45[1]  #180 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_45[2]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_3 = True  #180 (line in Coconut source)
                if _coconut_match_check_3:  #180 (line in Coconut source)
                    names = _coconut_match_set_name_names  #180 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #180 (line in Coconut source)
                    before = _coconut_match_set_name_before  #180 (line in Coconut source)
                    between = _coconut_match_set_name_between  #180 (line in Coconut source)
                    after = _coconut_match_set_name_after  #180 (line in Coconut source)
                    if len(names) > len(between):  #180 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #180 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _substitute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)

                        return (names[len(between) + 1:], parts + [before + "".join(map((_coconut.operator.add), names, (*between, after))),])  #181 (line in Coconut source)
                    else:  #180 (line in Coconut source)
                        _coconut_match_check_3 = False  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #182 (line in Coconut source)
            if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2) and (_coconut.isinstance(_coconut_match_temp_47, Skip)):  #182 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46[0]  #182 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_46[1]  #182 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Skip and _coconut.len(_coconut_match_temp_47) == 0 else _coconut_match_data_fields(_coconut_match_temp_47, Skip, 'Skip', 0)  #182 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) >= 1) and (_coconut_match_temp_49 is not None):  #182 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_48[0]  #182 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut.list(_coconut_match_temp_48)[1:]  #182 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_50  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                names = _coconut_match_set_name_names  #182 (line in Coconut source)
                left = _coconut_match_set_name_left  #182 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #182 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #182 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _substitute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)

                return (left, parts + names.split("/")[:-1])  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #183 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 2) and (_coconut.isinstance(_coconut_match_temp_52, Skip1)):  #183 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_51[0]  #183 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_51[1]  #183 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Skip1 and _coconut.len(_coconut_match_temp_52) == 0 else _coconut_match_data_fields(_coconut_match_temp_52, Skip1, 'Skip1', 0)  #183 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_53) >= 1) and (_coconut_match_temp_54 is not None):  #183 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_53[0]  #183 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut.list(_coconut_match_temp_53)[1:]  #183 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_55  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)
                names = _coconut_match_set_name_names  #183 (line in Coconut source)
                left = _coconut_match_set_name_left  #183 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #183 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #183 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _substitute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)

                return (left, parts + names.split("/")[:-1])  #183 (line in Coconut source)

        if not _coconut_match_check_3:  #184 (line in Coconut source)
            if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_3 = True  #184 (line in Coconut source)
            if _coconut_match_check_3:  #184 (line in Coconut source)

                return _coconut_tail_call_of(error)("Substitution failed: a pattern has more *s than there were matches")  #184 (line in Coconut source)



        if _coconut_match_check_3 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _substitute:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




def substitute(names: T.List[str], pattern: str) -> str:  #187 (line in Coconut source)
    """
    substitute :: [String] -> FilePattern -> FilePath
    -- the opposite of extract
    """  #191 (line in Coconut source)
    _coconut_where___0, _coconut_where_parts_0 = (reduce)(_substitute, _pattern(pattern), (names, []))  #193 (line in Coconut source)


# Finding all of the files that match some patterns, without looking in a
#  directory that couldn't have any:


    return "/".join(_coconut_where_parts_0)  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(substitute)  #187 (line in Coconut source)


class Walk(_coconut.typing.NamedTuple("Walk", [("matching", '_coconut.typing.Callable[[T.List[str]], (_coconut.typing.Tuple[T.List[str], T.List[(_coconut.typing.Tuple[str, Walk])]])]'), ("names", '_coconut.typing.Optional[T.List[str]]')])):  #200 (line in Coconut source)
    """
    data Walk
    -- matching gives which of a directory's names are of files that match,
    --  and where to go on; names has the only names it could give, if they're
    --  known without looking at the directory
    """  #206 (line in Coconut source)


    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('matching', 'names')  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        matching: _coconut.typing.Callable[[T.List[str]], (_coconut.typing.Tuple[T.List[str], T.List[(_coconut.typing.Tuple[str, Walk])]])]  #200 (line in Coconut source)
        names: _coconut.typing.Optional[T.List[str]]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matching, names,) = _coconut.data_field_getters(2)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matching', 'names'))  #200 (line in Coconut source)

if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _optimise(pats: T.Tuple[_Pat, ...]) -> T.Tuple[_Pat, ...]:  #209 (line in Coconut source)

        _coconut_case_item_17 = pats  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #211 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) >= 2  #211 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, Skip)  #211 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Skip)  #211 (line in Coconut source)
            _coconut_case_pats_0 = _coconut.list(_coconut_case_item_17)[2:]  #211 (line in Coconut source)
            return _optimise((Skip(), *_coconut_case_pats_0))  #211 (line in Coconut source)
        _coconut_case_item_20 = pats  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence)  #212 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) >= 2  #212 (line in Coconut source)
            _coconut_case_item_21 = _coconut_case_item_20[0]  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, Skip)  #212 (line in Coconut source)
            _coconut_case_item_22 = _coconut_case_item_20[1]  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, Star)  #212 (line in Coconut source)
            _coconut_case_pats_1 = _coconut.list(_coconut_case_item_20)[2:]  #212 (line in Coconut source)
            return _optimise((Skip1(), *_coconut_case_pats_1))  #212 (line in Coconut source)
        _coconut_case_item_23 = pats  #213 (line in Coconut source)
        if _coconut.bool():  #213 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #213 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) >= 2  #213 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #213 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, Star)  #213 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #213 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, Skip)  #213 (line in Coconut source)
            _coconut_case_pats_2 = _coconut.list(_coconut_case_item_23)[2:]  #213 (line in Coconut source)
            return _optimise((Skip1(), *_coconut_case_pats_2))  #213 (line in Coconut source)
        _coconut_case_item_26 = pats  #214 (line in Coconut source)
        if _coconut.bool():  #214 (line in Coconut source)
            pat = _coconut_sentinel  #214 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence)  #214 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) >= 1  #214 (line in Coconut source)
            _coconut_case_pats_3 = _coconut.list(_coconut_case_item_26)[1:]  #214 (line in Coconut source)
            return (pat, *_optimise(tuple(_coconut_case_pats_3)))  #214 (line in Coconut source)
        if _coconut.isinstance(pats, _coconut.abc.Sequence) and _coconut.len(pats) == 0:  #215 (line in Coconut source)
            return ()  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('1 pats', {"pats": 'T.Tuple[_Pat, ...]', "return": 'T.Tuple[_Pat, ...]'})  #210 (line in Coconut source)
    def _optimise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #209 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #209 (line in Coconut source)
        while True:  #209 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
            if not _coconut_match_check_4:  #211 (line in Coconut source)
                if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #211 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut.list(_coconut_match_args[0])  #211 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_56) >= 2:  #211 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_temp_56[0]  #211 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_56[1]  #211 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_57, Skip)) and (_coconut.isinstance(_coconut_match_temp_58, Skip)):  #211 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Skip and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Skip, 'Skip', 0)  #211 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Skip and _coconut.len(_coconut_match_temp_58) == 0 else _coconut_match_data_fields(_coconut_match_temp_58, Skip, 'Skip', 0)  #211 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut_match_temp_56[2:]  #211 (line in Coconut source)
                                if (_coconut_match_temp_59 is not None) and (_coconut_match_temp_60 is not None):  #211 (line in Coconut source)
                                    _coconut_match_set_name_pats = _coconut_match_temp_61  #211 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                        _coconut_match_check_4 = True  #211 (line in Coconut source)
                if _coconut_match_check_4:  #211 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #211 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #211 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimise:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)

                    try:  #211 (line in Coconut source)
                        _coconut_tre_check_0 = _optimise is _coconut_recursive_func_1  #211 (line in Coconut source)
                    except _coconut.NameError:  #211 (line in Coconut source)
                        _coconut_tre_check_0 = False  #211 (line in Coconut source)
                    if _coconut_tre_check_0:  #211 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Skip(), *pats))  #211 (line in Coconut source)
                        continue  #211 (line in Coconut source)
                    else:  #211 (line in Coconut source)
                        return _coconut_tail_call_of(_optimise)((Skip(), *pats))  #211 (line in Coconut source)


            if not _coconut_match_check_4:  #212 (line in Coconut source)
                if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #212 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut.list(_coconut_match_args[0])  #212 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_62) >= 2:  #212 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_temp_62[0]  #212 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_62[1]  #212 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_63, Skip)) and (_coconut.isinstance(_coconut_match_temp_64, Star)):  #212 (line in Coconut source)
                                _coconut_match_temp_65 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Skip and _coconut.len(_coconut_match_temp_63) == 0 else _coconut_match_data_fields(_coconut_match_temp_63, Skip, 'Skip', 0)  #212 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Star and _coconut.len(_coconut_match_temp_64) == 0 else _coconut_match_data_fields(_coconut_match_temp_64, Star, 'Star', 0)  #212 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_62[2:]  #212 (line in Coconut source)
                                if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #212 (line in Coconut source)
                                    _coconut_match_set_name_pats = _coconut_match_temp_67  #212 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                        _coconut_match_check_4 = True  #212 (line in Coconut source)
                if _coconut_match_check_4:  #212 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #212 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #212 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimise:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)

                    try:  #212 (line in Coconut source)
                        _coconut_tre_check_0 = _optimise is _coconut_recursive_func_1  #212 (line in Coconut source)
                    except _coconut.NameError:  #212 (line in Coconut source)
                        _coconut_tre_check_0 = False  #212 (line in Coconut source)
                    if _coconut_tre_check_0:  #212 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Skip1(), *pats))  #212 (line in Coconut source)
                        continue  #212 (line in Coconut source)
                    else:  #212 (line in Coconut source)
                        return _coconut_tail_call_of(_optimise)((Skip1(), *pats))  #212 (line in Coconut source)


            if not _coconut_match_check_4:  #213 (line in Coconut source)
                if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #213 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut.list(_coconut_match_args[0])  #213 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_68) >= 2:  #213 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_68[0]  #213 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_68[1]  #213 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_69, Star)) and (_coconut.isinstance(_coconut_match_temp_70, Skip)):  #213 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Star and _coconut.len(_coconut_match_temp_69) == 0 else _coconut_match_data_fields(_coconut_match_temp_69, Star, 'Star', 0)  #213 (line in Coconut source)
                                _coconut_match_temp_72 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is Skip and _coconut.len(_coconut_match_temp_70) == 0 else _coconut_match_data_fields(_coconut_match_temp_70, Skip, 'Skip', 0)  #213 (line in Coconut source)
                                _coconut_match_temp_73 = _coconut_match_temp_68[2:]  #213 (line in Coconut source)
                                if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None):  #213 (line in Coconut source)
                                    _coconut_match_set_name_pats = _coconut_match_temp_73  #213 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                        _coconut_match_check_4 = True  #213 (line in Coconut source)
                if _coconut_match_check_4:  #213 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #213 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #213 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimise:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                    try:  #213 (line in Coconut source)
                        _coconut_tre_check_0 = _optimise is _coconut_recursive_func_1  #213 (line in Coconut source)
                    except _coconut.NameError:  #213 (line in Coconut source)
                        _coconut_tre_check_0 = False  #213 (line in Coconut source)
                    if _coconut_tre_check_0:  #213 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Skip1(), *pats))  #213 (line in Coconut source)
                        continue  #213 (line in Coconut source)
                    else:  #213 (line in Coconut source)
                        return _coconut_tail_call_of(_optimise)((Skip1(), *pats))  #213 (line in Coconut source)


            if not _coconut_match_check_4:  #214 (line in Coconut source)
                if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #214 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut.list(_coconut_match_args[0])  #214 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_74) >= 1:  #214 (line in Coconut source)
                            _coconut_match_set_name_pat = _coconut_match_temp_74[0]  #214 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_temp_74[1:]  #214 (line in Coconut source)
                            _coconut_match_set_name_pats = _coconut_match_temp_75  #214 (line in Coconut source)
                            if not _coconut_match_kwargs:  #214 (line in Coconut source)
                                _coconut_match_check_4 = True  #214 (line in Coconut source)
                if _coconut_match_check_4:  #214 (line in Coconut source)
                    pat = _coconut_match_set_name_pat  #214 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #214 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #214 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimise:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)

                    return (pat, *_optimise(tuple(pats)))  #214 (line in Coconut source)

            if not _coconut_match_check_4:  #215 (line in Coconut source)
                if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #215 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list) or _coconut.isinstance(_coconut_match_temp_76, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_76) == 0):  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_4 = True  #215 (line in Coconut source)
                if _coconut_match_check_4:  #215 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_76, _coconut.str_like_types)):  #215 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _optimise:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                    return ()  #215 (line in Coconut source)



            if _coconut_match_check_4 is False:  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _optimise:', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            return None  #209 (line in Coconut source)

    _coconut_recursive_func_1 = _optimise  #209 (line in Coconut source)



def _all_skips(pats: T.Tuple[_Pat, ...]) -> bool:  #218 (line in Coconut source)
    return all((pat == Skip() for pat in pats))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_skips)  #218 (line in Coconut source)


if TYPE_CHECKING:  #221 (line in Coconut source)
    def _next_parts(pats: T.Tuple[_Pat, ...]) -> T.List[(_coconut.typing.Tuple[_Pat, T.Tuple[_Pat, ...]])]:  #221 (line in Coconut source)
# (for a directory to go into: what its name is, and then what's under it)
        _coconut_case_item_27 = pats  #224 (line in Coconut source)
        if _coconut.bool():  #224 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, _coconut.abc.Sequence)  #224 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_27) >= 1  #224 (line in Coconut source)
            _coconut_case_item_28 = _coconut_case_item_27[0]  # pyright: ignore[reportGeneralTypeIssues]  #224 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, Skip1)  #224 (line in Coconut source)
            _coconut_case_pats_4 = _coconut.list(_coconut_case_item_27)[1:]  #224 (line in Coconut source)
            return [(Star(), (Skip(), *_coconut_case_pats_4)),]  #224 (line in Coconut source)
        _coconut_case_item_29 = pats  #225 (line in Coconut source)
        if _coconut.bool():  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, _coconut.abc.Sequence)  #225 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_29) >= 1  #225 (line in Coconut source)
            _coconut_case_item_30 = _coconut_case_item_29[0]  # pyright: ignore[reportGeneralTypeIssues]  #225 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Skip)  #225 (line in Coconut source)
            _coconut_case_pats_5 = _coconut.list(_coconut_case_item_29)[1:]  #225 (line in Coconut source)
            return [(Star(), (Skip(), *_coconut_case_pats_5)),] + _next_parts(tuple(_coconut_case_pats_5))  #225 (line in Coconut source)
        _coconut_case_item_31 = pats  #226 (line in Coconut source)
        if _coconut.bool():  #226 (line in Coconut source)
            pat = _coconut_sentinel  #226 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, _coconut.abc.Sequence)  #226 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_31) >= 1  #226 (line in Coconut source)
            _coconut_case_pats_6 = _coconut.list(_coconut_case_item_31)[1:]  #226 (line in Coconut source)
            if _coconut_case_pats_6:  #226 (line in Coconut source)
                return [(pat, tuple(_coconut_case_pats_6)),]  #226 (line in Coconut source)
        return []  #227 (line in Coconut source)


else:  #221 (line in Coconut source)
    @_coconut_match_params('1 pats', {"pats": 'T.Tuple[_Pat, ...]', "return": 'T.List[(_coconut.typing.Tuple[_Pat, T.Tuple[_Pat, ...]])]'})  #221 (line in Coconut source)
    def _next_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_5:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #224 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut.list(_coconut_match_args[0])  #224 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_77) >= 1:  #224 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_77[0]  #224 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_78, Skip1):  #224 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Skip1 and _coconut.len(_coconut_match_temp_78) == 0 else _coconut_match_data_fields(_coconut_match_temp_78, Skip1, 'Skip1', 0)  #224 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_temp_77[1:]  #224 (line in Coconut source)
                            if _coconut_match_temp_79 is not None:  #224 (line in Coconut source)
                                _coconut_match_set_name_pats = _coconut_match_temp_80  #224 (line in Coconut source)
                                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                                    _coconut_match_check_5 = True  #224 (line in Coconut source)
            if _coconut_match_check_5:  #224 (line in Coconut source)
                pats = _coconut_match_set_name_pats  #224 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #224 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #224 (line in Coconut source)

                return [(Star(), (Skip(), *pats)),]  #224 (line in Coconut source)

        if not _coconut_match_check_5:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #225 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut.list(_coconut_match_args[0])  #225 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_81) >= 1:  #225 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81[0]  #225 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_82, Skip):  #225 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82 if _coconut_type(_coconut_match_temp_82) is Skip and _coconut.len(_coconut_match_temp_82) == 0 else _coconut_match_data_fields(_coconut_match_temp_82, Skip, 'Skip', 0)  #225 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut_match_temp_81[1:]  #225 (line in Coconut source)
                            if _coconut_match_temp_83 is not None:  #225 (line in Coconut source)
                                _coconut_match_set_name_pats = _coconut_match_temp_84  #225 (line in Coconut source)
                                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                    _coconut_match_check_5 = True  #225 (line in Coconut source)
            if _coconut_match_check_5:  #225 (line in Coconut source)
                pats = _coconut_match_set_name_pats  #225 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #225 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)

                return [(Star(), (Skip(), *pats)),] + _next_parts(tuple(pats))  #225 (line in Coconut source)

        if not _coconut_match_check_5:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #226 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut.list(_coconut_match_args[0])  #226 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_85) >= 1:  #226 (line in Coconut source)
                        _coconut_match_set_name_pat = _coconut_match_temp_85[0]  #226 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_85[1:]  #226 (line in Coconut source)
                        _coconut_match_set_name_pats = _coconut_match_temp_86  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_5 = True  #226 (line in Coconut source)
            if _coconut_match_check_5:  #226 (line in Coconut source)
                pat = _coconut_match_set_name_pat  #226 (line in Coconut source)
                pats = _coconut_match_set_name_pats  #226 (line in Coconut source)
                if pats:  #226 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #226 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_parts:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)

                    return [(pat, tuple(pats)),]  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_5 = False  #226 (line in Coconut source)

        if not _coconut_match_check_5:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_5 = True  #227 (line in Coconut source)
            if _coconut_match_check_5:  #227 (line in Coconut source)

                return []  #227 (line in Coconut source)



        if _coconut_match_check_5 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_parts:', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _last_part(pats: T.Tuple[_Pat, ...]) -> T.List[_Pat]:  #230 (line in Coconut source)

        _coconut_case_item_32 = pats  #233 (line in Coconut source)
        if _coconut.bool():  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, _coconut.abc.Sequence)  #233 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_32) >= 1  #233 (line in Coconut source)
            _coconut_case_item_33 = _coconut_case_item_32[0]  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, Skip)  #233 (line in Coconut source)
            _coconut_case_pats_7 = _coconut.list(_coconut_case_item_32)[1:]  #233 (line in Coconut source)
            if not _all_skips(tuple(_coconut_case_pats_7)):  #233 (line in Coconut source)
                return _last_part(tuple(_coconut_case_pats_7))  #233 (line in Coconut source)
        _coconut_case_item_34 = pats  #234 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_pats_8 = _coconut_sentinel  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence)  #234 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_34) >= 1  #234 (line in Coconut source)
            _coconut_case_item_35 = _coconut_case_item_34[0]  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_35, Skip) or _coconut.isinstance(_coconut_case_item_35, Skip1))  #234 (line in Coconut source)
            return [Star(),] if _all_skips(tuple(_coconut_case_pats_8)) else []  #234 (line in Coconut source)
        _coconut_case_item_36 = pats  #235 (line in Coconut source)
        if _coconut.bool():  #235 (line in Coconut source)
            pat = _coconut_sentinel  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_36, _coconut.abc.Sequence)  #235 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_36) >= 1  #235 (line in Coconut source)
            _coconut_case_pats_9 = _coconut.list(_coconut_case_item_36)[1:]  #235 (line in Coconut source)
            return [pat,] if _all_skips(tuple(_coconut_case_pats_9)) else []  #235 (line in Coconut source)
        if _coconut.isinstance(pats, _coconut.abc.Sequence) and _coconut.len(pats) == 0:  #236 (line in Coconut source)
            return []  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('1 pats', {"pats": 'T.Tuple[_Pat, ...]', "return": 'T.List[_Pat]'})  # (for a file: what its name is, if anything would do)  #231 (line in Coconut source)
    def _last_part(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #230 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #230 (line in Coconut source)
        while True:  #230 (line in Coconut source)
            _coconut_match_check_6 = False  # type: _coconut.bool  #230 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
            if not _coconut_match_check_6:  #233 (line in Coconut source)
                if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #233 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut.list(_coconut_match_args[0])  #233 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_87) >= 1:  #233 (line in Coconut source)
                            _coconut_match_temp_88 = _coconut_match_temp_87[0]  #233 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_88, Skip):  #233 (line in Coconut source)
                                _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is Skip and _coconut.len(_coconut_match_temp_88) == 0 else _coconut_match_data_fields(_coconut_match_temp_88, Skip, 'Skip', 0)  #233 (line in Coconut source)
                                _coconut_match_temp_90 = _coconut_match_temp_87[1:]  #233 (line in Coconut source)
                                if _coconut_match_temp_89 is not None:  #233 (line in Coconut source)
                                    _coconut_match_set_name_pats = _coconut_match_temp_90  #233 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                        _coconut_match_check_6 = True  #233 (line in Coconut source)
                if _coconut_match_check_6:  #233 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #233 (line in Coconut source)
                    if not _all_skips(tuple(pats)):  #233 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #233 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _last_part:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                        try:  #233 (line in Coconut source)
                            _coconut_tre_check_0 = _last_part is _coconut_recursive_func_2  #233 (line in Coconut source)
                        except _coconut.NameError:  #233 (line in Coconut source)
                            _coconut_tre_check_0 = False  #233 (line in Coconut source)
                        if _coconut_tre_check_0:  #233 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(tuple(pats))  #233 (line in Coconut source)
                            continue  #233 (line in Coconut source)
                        else:  #233 (line in Coconut source)
                            return _coconut_tail_call_of(_last_part)(tuple(pats))  #233 (line in Coconut source)

                    else:  #233 (line in Coconut source)
                        _coconut_match_check_6 = False  #233 (line in Coconut source)

            if not _coconut_match_check_6:  #234 (line in Coconut source)
                if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #234 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut.list(_coconut_match_args[0])  #234 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_91) >= 1:  #234 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut_match_temp_91[0]  #234 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut_match_temp_91[1:]  #234 (line in Coconut source)
                            _coconut_match_set_name_pats = _coconut_match_temp_93  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_6 = True  #234 (line in Coconut source)
                if _coconut_match_check_6:  #234 (line in Coconut source)
                    _coconut_match_check_6 = False  #234 (line in Coconut source)
                    if not _coconut_match_check_6:  #234 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_92, Skip):  #234 (line in Coconut source)
                            _coconut_match_temp_94 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is Skip and _coconut.len(_coconut_match_temp_92) == 0 else _coconut_match_data_fields(_coconut_match_temp_92, Skip, 'Skip', 0)  #234 (line in Coconut source)
                            if _coconut_match_temp_94 is not None:  #234 (line in Coconut source)
                                _coconut_match_check_6 = True  #234 (line in Coconut source)

                    if not _coconut_match_check_6:  #234 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_92  #234 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_95, Skip1):  #234 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Skip1 and _coconut.len(_coconut_match_temp_95) == 0 else _coconut_match_data_fields(_coconut_match_temp_95, Skip1, 'Skip1', 0)  #234 (line in Coconut source)
                            if _coconut_match_temp_96 is not None:  #234 (line in Coconut source)
                                _coconut_match_check_6 = True  #234 (line in Coconut source)


                if _coconut_match_check_6:  #234 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #234 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _last_part:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)

                    return [Star(),] if _all_skips(tuple(pats)) else []  #234 (line in Coconut source)

            if not _coconut_match_check_6:  #235 (line in Coconut source)
                if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable)):  #235 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut.list(_coconut_match_args[0])  #235 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_97) >= 1:  #235 (line in Coconut source)
                            _coconut_match_set_name_pat = _coconut_match_temp_97[0]  #235 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut_match_temp_97[1:]  #235 (line in Coconut source)
                            _coconut_match_set_name_pats = _coconut_match_temp_98  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_6 = True  #235 (line in Coconut source)
                if _coconut_match_check_6:  #235 (line in Coconut source)
                    pat = _coconut_match_set_name_pat  #235 (line in Coconut source)
                    pats = _coconut_match_set_name_pats  #235 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #235 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _last_part:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #235 (line in Coconut source)

                    return [pat,] if _all_skips(tuple(pats)) else []  #235 (line in Coconut source)

            if not _coconut_match_check_6:  #236 (line in Coconut source)
                if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[0]  #236 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list) or _coconut.isinstance(_coconut_match_temp_99, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_99) == 0):  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_6 = True  #236 (line in Coconut source)
                if _coconut_match_check_6:  #236 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_99, _coconut.str_like_types)):  #236 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _last_part:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)

                    return []  #236 (line in Coconut source)



            if _coconut_match_check_6 is False:  #230 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _last_part:', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)
            return None  #230 (line in Coconut source)

    _coconut_recursive_func_2 = _last_part  #230 (line in Coconut source)



if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _literal(pat: _Pat) -> Either[_Pat, str]:  #239 (line in Coconut source)

        if _coconut.isinstance(pat, Lit):  #241 (line in Coconut source)
            name = pat.name  #241 (line in Coconut source)
            return Right(name)  #241 (line in Coconut source)
        return Left(pat)  #242 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 pat', {"pat": '_Pat', "return": 'Either[_Pat, str]'})  #240 (line in Coconut source)
    def _literal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        if not _coconut_match_check_7:  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, Lit):  #241 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_temp_100 if _coconut_type(_coconut_match_temp_100) is Lit and _coconut.len(_coconut_match_temp_100) == 1 else _coconut_match_data_fields(_coconut_match_temp_100, Lit, 'Lit', 1)  #241 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_101[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_7 = True  #241 (line in Coconut source)
            if _coconut_match_check_7:  #241 (line in Coconut source)
                name = _coconut_match_set_name_name  #241 (line in Coconut source)

                return _coconut_tail_call_of(Right)(name)  #241 (line in Coconut source)

        if not _coconut_match_check_7:  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pat" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pat")  #242 (line in Coconut source)
                _coconut_match_set_name_pat = _coconut_match_temp_102  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_7 = True  #242 (line in Coconut source)
            if _coconut_match_check_7:  #242 (line in Coconut source)
                pat = _coconut_match_set_name_pat  #242 (line in Coconut source)

                return _coconut_tail_call_of(Left)(pat)  #242 (line in Coconut source)



        if _coconut_match_check_7 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _literal:', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




@_functools.lru_cache(maxsize=None)  #245 (line in Coconut source)
def _matches_one(pat: _Pat, name: str) -> bool:  #246 (line in Coconut source)
    return _re.fullmatch(_part_regex(pat), name + "/") is not None  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches_one)  #245 (line in Coconut source)


def _walk(pats: T.Tuple[T.Tuple[_Pat, ...], ...]) -> Walk:  #249 (line in Coconut source)
    _coconut_where_last_0 = (  #251 (line in Coconut source)
        (list)(  #256 (line in Coconut source)
        (dict.fromkeys)(  #255 (line in Coconut source)
        (flatten)(  #254 (line in Coconut source)
        (map)(_last_part, pats)))))  #253 (line in Coconut source)
    _coconut_where_following_0 = (  #258 (line in Coconut source)
        (list)(  #262 (line in Coconut source)
        (flatten)(  #261 (line in Coconut source)
        (map)(_next_parts, pats))))  #260 (line in Coconut source)
    _coconut_where_patterns_0, _coconut_where_names_0 = partitionEithers(map(_literal, _coconut_where_last_0))  #264 (line in Coconut source)
    _coconut_where_next_patterns_0, _coconut_where_next_names_0 = partitionEithers((_literal(pat) for pat, _ in _coconut_where_following_0))  #265 (line in Coconut source)

    @_coconut_tco  #267 (line in Coconut source)
    def _coconut_where_under_0(name: str) -> T.Tuple[T.Tuple[_Pat, ...], ...]:  #267 (line in Coconut source)
        return _coconut_tail_call_of((tuple))(dict.fromkeys((pats for pat, pats in _coconut_where_following_0 if _matches_one(pat, name))))  #268 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_under_0, None, lambda: {"str": lambda: str, "T": lambda: T, "_Pat": lambda: _Pat})  #267 (line in Coconut source)


    def _coconut_where_matching_0(present: T.List[str]) -> (_coconut.typing.Tuple[T.List[str], T.List[(_coconut.typing.Tuple[str, Walk])]]):  #270 (line in Coconut source)
        return ([name for name in present if any((_matches_one(pat, name) for pat in _coconut_where_last_0))],  #271 (line in Coconut source)
            [(name, _walk(inside)) for name in present for inside in [_coconut_where_under_0(name),] if inside])  #272 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_matching_0, None, lambda: {"T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut, "Walk": lambda: Walk})  #270 (line in Coconut source)


    return Walk(_coconut_where_matching_0, None if _coconut_where_patterns_0 or _coconut_where_next_patterns_0 else _coconut_where_names_0 + [name for name in _coconut_where_next_names_0 if name not in _coconut_where_names_0])  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #249 (line in Coconut source)


def walk(patterns: _coconut.typing.Iterable[str]) -> (_coconut.typing.Tuple[bool, Walk]):  #276 (line in Coconut source)
    """
    walk :: [FilePattern] -> (Bool, Walk)
    -- how to find the files that match any of patterns, and whether the
    --  directory itself does
    """  #281 (line in Coconut source)
    _coconut_where_pats_0 = (  #283 (line in Coconut source)
        (tuple)(  #286 (line in Coconut source)
        (map)(lambda pattern: tuple((pat for pat in _optimise(_pattern(pattern)) if pat != Lit("."))), patterns)))  #285 (line in Coconut source)


    return (any(("" == pattern or (_coconut_op_U3f_U3d_U3d)(pattern, "") for pattern in patterns)), _walk(_coconut_where_pats_0))  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(walk)  #276 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "matchesAny",  #291 (line in Coconut source)
    "filePattern",  #292 (line in Coconut source)
    "simple",  #293 (line in Coconut source)
    "compatible",  #294 (line in Coconut source)
    "extract",  #295 (line in Coconut source)
    "substitute",  #296 (line in Coconut source)
    "Walk",  #297 (line in Coconut source)
    "walk", "_coconut_op_U3f_U3d_U3d", "_coconut_op_U3c_U2f_U2f_U3e",  #298 (line in Coconut source)
    "FilePattern",  #301 (line in Coconut source)
    "Lit",  #302 (line in Coconut source)
    "Star",  #303 (line in Coconut source)
    "Skip",  #304 (line in Coconut source)
    "Skip1",  #305 (line in Coconut source)
    "Stars"]  #306 (line in Coconut source)
