#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84772ace

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Base/Warnings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Base.Warnings (the HaTeX package): finds mistakes in LaTeX, such
as references to labels that aren't there.

    check(checkAll, document(ref("here")))
    # [UndefinedLabel(name='here'), NoClassSelected()]
"""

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



from prelude.Text.LaTeX.Base.Internal import FixArg  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEnv  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXSeq  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Syntax import insides  #18 (line in Coconut source)


class _coconut_union_Warning(_coconut.union_base):  #21 (line in Coconut source)
    """
    data Warning = UnusedLabel Text | UndefinedLabel Text | NoClassSelected | NoDocumentInserted | CustomWarning Text
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnusedLabel], _coconut.typing.Type[UndefinedLabel], _coconut.typing.Type[NoClassSelected], _coconut.typing.Type[NoDocumentInserted], _coconut.typing.Type[CustomWarning]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Warning]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('UnusedLabel', 'UndefinedLabel', 'NoClassSelected', 'NoDocumentInserted', 'CustomWarning')  #21 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Warning = _coconut.class_named(_coconut_py_str('Warning'))(_coconut_union_Warning)  #21 (line in Coconut source)
class UnusedLabel(_coconut_union_Warning, _coconut.NamedTuple("UnusedLabel", [("name", 'str')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('name',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        name: str  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #25 (line in Coconut source)
class UndefinedLabel(_coconut_union_Warning, _coconut.NamedTuple("UndefinedLabel", [("name", 'str')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('name',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        name: str  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #26 (line in Coconut source)
class NoClassSelected(_coconut_union_Warning, _coconut.collections.namedtuple("NoClassSelected", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class NoDocumentInserted(_coconut_union_Warning, _coconut.collections.namedtuple("NoDocumentInserted", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class CustomWarning(_coconut_union_Warning, _coconut.NamedTuple("CustomWarning", [("text", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('text',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        text: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #29 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Warning: _coconut.typing.TypeAlias = UnusedLabel | UndefinedLabel | NoClassSelected | NoDocumentInserted | CustomWarning  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_Warning.__union_variants__ = (UnusedLabel, UndefinedLabel, NoClassSelected, NoDocumentInserted, CustomWarning)  #21 (line in Coconut source)
    _coconut_union_Warning.__union__ = _coconut_union_Warning  #21 (line in Coconut source)
    Warning = _coconut_union_Warning  #21 (line in Coconut source)

class TeXCheck(_coconut.NamedTuple("TeXCheck", [("check", '_coconut.typing.Callable[[LaTeX], _coconut.typing.Sequence[Warning]]')])):  #32 (line in Coconut source)
    """
    newtype TeXCheck = TC {check :: LaTeX -> [Warning]}
    -- a Monoid, whose (<>) does both checks
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('check',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        check: _coconut.typing.Callable[[LaTeX], _coconut.typing.Sequence[Warning]]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __mappend__(self, other: TeXCheck) -> TeXCheck:  #38 (line in Coconut source)
        return TeXCheck(  #38 (line in Coconut source)
            lambda l: [*self.check(l), *other.check(l)])  #39 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __mempty__() -> TeXCheck:  #43 (line in Coconut source)
        return TeXCheck(const([]))  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #43 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def check(checks: TeXCheck, l: LaTeX) -> _coconut.typing.Sequence[Warning]:  #46 (line in Coconut source)
    """
    check :: TeXCheck -> LaTeX -> [Warning]
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(checks.check)(l)  #50 (line in Coconut source)


#: checkFromFunction :: (LaTeX -> [Warning]) -> TeXCheck
if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #46 (line in Coconut source)


checkFromFunction = TeXCheck  #54 (line in Coconut source)


def _outermost(l: LaTeX) -> _coconut.typing.Iterable[LaTeX]:  #57 (line in Coconut source)
    """A piece of LaTeX and what's in it, if it's a sequence or in braces."""  #58 (line in Coconut source)
    return (  #59 (line in Coconut source)
        flatten(map(_outermost, insides(l)))  #60 (line in Coconut source)
        if (isinstance)(l, (TeXSeq, TeXBraces))  #61 (line in Coconut source)
        else [l,])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outermost)  #57 (line in Coconut source)


def _unless(found: _coconut.typing.Callable[[LaTeX], bool], warning: Warning) -> TeXCheck:  #66 (line in Coconut source)
    return TeXCheck(  #66 (line in Coconut source)
        lambda l: [] if any(map(found, _outermost(l))) else [warning,])  #67 (line in Coconut source)


#: checkClass :: TeXCheck -- is there a documentclass?
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless)  #66 (line in Coconut source)


checkClass: TeXCheck = _unless(  #72 (line in Coconut source)
    lambda l: (isinstance)(l, TeXComm) and l.name == "documentclass", NoClassSelected())  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #72 (line in Coconut source)
    _coconut.globals())  #73 (line in Coconut source)

#: checkDoc :: TeXCheck -- is there a document?
checkDoc: TeXCheck = _unless(  #77 (line in Coconut source)
    lambda l: (isinstance)(l, TeXEnv) and l.name == "document", NoDocumentInserted())  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #77 (line in Coconut source)
    _coconut.globals())  #78 (line in Coconut source)


def _labels(l: LaTeX) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, bool])]:  #82 (line in Coconut source)
    """The labels in some LaTeX, each with whether it's used there, not defined."""  #83 (line in Coconut source)
    _coconut_match_to_0 = l  #84 (line in Coconut source)
    _coconut_match_check_0 = False  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #84 (line in Coconut source)
        _coconut_match_set_name_label = _coconut.unmatched  #84 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.unmatched  #84 (line in Coconut source)
        name = _coconut.unmatched  #84 (line in Coconut source)
        label = _coconut.unmatched  #84 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, TeXComm if TYPE_CHECKING or _coconut_type(TeXComm) is _coconut_type else _coconut_checkable(TeXComm)):  #84 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_0, TeXComm, 'TeXComm', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #84 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1[0]  #84 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_temp_1[1]  #84 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 1):  #84 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, FixArg if TYPE_CHECKING or _coconut_type(FixArg) is _coconut_type else _coconut_checkable(FixArg)):  #84 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, FixArg, 'FixArg', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #84 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #84 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, TeXRaw if TYPE_CHECKING or _coconut_type(TeXRaw) is _coconut_type else _coconut_checkable(TeXRaw)):  #84 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, TeXRaw, 'TeXRaw', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #84 (line in Coconut source)
                                _coconut_match_set_name_label = _coconut_match_temp_6[0]  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
    if _coconut_match_check_0:  #84 (line in Coconut source)
        _coconut_match_check_0 = False  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_temp_0 == "label":  #84 (line in Coconut source)
                _coconut_match_check_0 = True  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_temp_0 == "ref":  #84 (line in Coconut source)
                _coconut_match_check_0 = True  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_temp_0 == "pageref":  #84 (line in Coconut source)
                _coconut_match_check_0 = True  #84 (line in Coconut source)

    if _coconut_match_check_0:  #84 (line in Coconut source)
        name = _coconut_match_set_name_name  #84 (line in Coconut source)
        label = _coconut_match_set_name_label  #84 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #84 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match TeXComm("label" | "ref" | "pageref" as name, [FixArg(TeXRaw(label))]) in l:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
    if _coconut_match_check_0:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            assert name is not None  #84 (line in Coconut source)
        return [(label, name != "label"),]  #85 (line in Coconut source)
    return (  #86 (line in Coconut source)
        (flatten)(  #90 (line in Coconut source)
        (map)(_labels,  #89 (line in Coconut source)
        (insides)(l))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_labels)  #82 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    def _about(label: str, uses: _coconut.typing.Sequence[bool]) -> _coconut.typing.Sequence[Warning]:  #94 (line in Coconut source)

        if all(uses):  #96 (line in Coconut source)
            return [UndefinedLabel(label),]  #96 (line in Coconut source)
        if not any(uses):  #97 (line in Coconut source)
            return [UnusedLabel(label),]  #97 (line in Coconut source)
        return []  #98 (line in Coconut source)


#: checkLabels :: TeXCheck -- is every label that's used defined, and the other way round?
else:  #94 (line in Coconut source)
    @_coconut_match_params('0 label, uses', {"label": 'str', "uses": '_coconut.typing.Sequence[bool]', "return": '_coconut.typing.Sequence[Warning]'})  #94 (line in Coconut source)
    def _about(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("uses" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #96 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("uses")  #96 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_7  #96 (line in Coconut source)
                _coconut_match_set_name_uses = _coconut_match_temp_8  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                label = _coconut_match_set_name_label  #96 (line in Coconut source)
                uses = _coconut_match_set_name_uses  #96 (line in Coconut source)
                if all(uses):  #96 (line in Coconut source)

                    return [UndefinedLabel(label),]  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_1 = False  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("label" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("uses" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("label")  #97 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("uses")  #97 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_9  #97 (line in Coconut source)
                _coconut_match_set_name_uses = _coconut_match_temp_10  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                label = _coconut_match_set_name_label  #97 (line in Coconut source)
                uses = _coconut_match_set_name_uses  #97 (line in Coconut source)
                if not any(uses):  #97 (line in Coconut source)

                    return [UnusedLabel(label),]  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_1 = False  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)

                return []  #98 (line in Coconut source)




        if _coconut_match_check_1 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _about', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




checkLabels: TeXCheck = TeXCheck(  #102 (line in Coconut source)
    lambda l: [  #103 (line in Coconut source)
        warning  #104 (line in Coconut source)
        for label, uses in collectby(_coconut.operator.itemgetter((0)), _labels(l), _coconut.operator.itemgetter((1))).items()  #105 (line in Coconut source)
        for warning in _about(label, uses)])  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: checkAll :: TeXCheck
checkAll: TeXCheck = checkLabels.__mappend__(checkClass).__mappend__(checkDoc)  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "check",  #115 (line in Coconut source)
    "checkAll",  #116 (line in Coconut source)
    "checkClass",  #117 (line in Coconut source)
    "checkDoc",  #118 (line in Coconut source)
    "checkFromFunction",  #119 (line in Coconut source)
    "checkLabels",  #120 (line in Coconut source)
    "CustomWarning",  #121 (line in Coconut source)
    "NoClassSelected",  #122 (line in Coconut source)
    "NoDocumentInserted",  #123 (line in Coconut source)
    "TeXCheck",  #124 (line in Coconut source)
    "UndefinedLabel",  #125 (line in Coconut source)
    "UnusedLabel",  #126 (line in Coconut source)
    "Warning"]  #127 (line in Coconut source)
