#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe9df5835

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Blaze/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Blaze.Internal (the blaze-markup package): what markup is made of, and
functions that put it together. Text.Blaze has most of them, and the modules
in Text.Blaze.Html5 and so on have the elements and attributes.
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



import builtins as _builtins  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import Mempty  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.classes import Polymorphic  #10 (line in Coconut source)
from prelude.base.classes import Pure  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.instances import noInstance  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import Builder  #13 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #13 (line in Coconut source)



# What markup is made of:


class _coconut_union_ChoiceString(_coconut.union_base):  #22 (line in Coconut source)
    """
    data ChoiceString
        = Static StaticString | String String | ByteString ByteString
        | PreEscaped ChoiceString | External ChoiceString
        | AppendChoiceString ChoiceString ChoiceString | EmptyChoiceString
    -- a piece of text, which is escaped if it's a String. An External one,
    --  from inside a <script> or a <style>, isn't, but is left out if it has
    --  a "</" in it. (Haskell's Text is a String here.)
    """  #31 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Static], _coconut.typing.Type[String], _coconut.typing.Type[ByteString], _coconut.typing.Type[PreEscaped], _coconut.typing.Type[External], _coconut.typing.Type[AppendChoiceString], _coconut.typing.Type[EmptyChoiceString]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ChoiceString]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Static', 'String', 'ByteString', 'PreEscaped', 'External', 'AppendChoiceString', 'EmptyChoiceString')  #22 (line in Coconut source)

    def __mappend__(self: ChoiceString, other: ChoiceString) -> ChoiceString:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)
        return AppendChoiceString(  #40 (line in Coconut source)
            self, other)  #41 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> ChoiceString:  #45 (line in Coconut source)
        return EmptyChoiceString()  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #22 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ChoiceString = _coconut.class_named(_coconut_py_str('ChoiceString'))(_coconut_union_ChoiceString)  #22 (line in Coconut source)
class Static(_coconut_union_ChoiceString, _coconut.NamedTuple("Static", [("text", 'str')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('text',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        text: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #32 (line in Coconut source)
class String(_coconut_union_ChoiceString, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('text',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        text: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #33 (line in Coconut source)
class ByteString(_coconut_union_ChoiceString, _coconut.NamedTuple("ByteString", [("bytes", 'bytes')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('bytes',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        bytes: bytes  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bytes,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bytes',))  #34 (line in Coconut source)
class PreEscaped(_coconut_union_ChoiceString, _coconut.NamedTuple("PreEscaped", [("string", 'ChoiceString')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('string',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        string: ChoiceString  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #35 (line in Coconut source)
class External(_coconut_union_ChoiceString, _coconut.NamedTuple("External", [("string", 'ChoiceString')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('string',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        string: ChoiceString  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #36 (line in Coconut source)
class AppendChoiceString(_coconut_union_ChoiceString, _coconut.NamedTuple("AppendChoiceString", [("left", 'ChoiceString'), ("right", 'ChoiceString')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('left', 'right')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        left: ChoiceString  #37 (line in Coconut source)
        right: ChoiceString  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #37 (line in Coconut source)
class EmptyChoiceString(_coconut_union_ChoiceString, _coconut.collections.namedtuple("EmptyChoiceString", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    ChoiceString: _coconut.typing.TypeAlias = Static | String | ByteString | PreEscaped | External | AppendChoiceString | EmptyChoiceString  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_ChoiceString.__union_variants__ = (Static, String, ByteString, PreEscaped, External, AppendChoiceString, EmptyChoiceString)  #22 (line in Coconut source)
    _coconut_union_ChoiceString.__union__ = _coconut_union_ChoiceString  #22 (line in Coconut source)
    ChoiceString = _coconut_union_ChoiceString  #22 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_MarkupM: 'MarkupM[_coconut.typing.Any]'  #48 (line in Coconut source)
class _coconut_union_MarkupM(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #48 (line in Coconut source)
    """
    data MarkupM a
    -- some markup, and a result. Markup (MarkupM ()) is a Monoid, and a do
    --  block of it has all of its actions' markup:
    --
    --      @do
    --      async def page() -> Html:
    --          await h1("Cats")
    --          return p("They ", em("purr"), ".")
    """  #58 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_MarkupM[_coconut.typing.Any]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MarkupM[_coconut.typing.Any]]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('Parent', 'CustomParent', 'Leaf', 'CustomLeaf', 'Content', 'Comment', 'Append', 'AddAttribute', 'AddCustomAttribute', 'Empty', '_External')  #48 (line in Coconut source)
    """What every kind of markup can do."""  #71 (line in Coconut source)

    @staticmethod  #73 (line in Coconut source)
    def __pure__(x: T.Any) -> MarkupM[T.Any]:  #74 (line in Coconut source)
        return Empty(x)  #74 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[Parent[_coconut_typevar_A_0], CustomParent[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], CustomLeaf[_coconut_typevar_A_0], Content[_coconut_typevar_A_0], Comment[_coconut_typevar_A_0], Append[_coconut_typevar_A_0], AddAttribute[_coconut_typevar_A_0], AddCustomAttribute[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], _External[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> MarkupM[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #76 (line in Coconut source)
        return Append(  #76 (line in Coconut source)
            self, Empty(func(markupValue(self))))  #77 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Parent[_coconut_typevar_A_0], CustomParent[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], CustomLeaf[_coconut_typevar_A_0], Content[_coconut_typevar_A_0], Comment[_coconut_typevar_A_0], Append[_coconut_typevar_A_0], AddAttribute[_coconut_typevar_A_0], AddCustomAttribute[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], _External[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], MarkupM[_coconut_typevar_B_1]]) -> MarkupM[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return Append(  #80 (line in Coconut source)
            self, asMarkup(func(markupValue(self))))  #81 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[Parent[_coconut_typevar_A_0], CustomParent[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], CustomLeaf[_coconut_typevar_A_0], Content[_coconut_typevar_A_0], Comment[_coconut_typevar_A_0], Append[_coconut_typevar_A_0], AddAttribute[_coconut_typevar_A_0], AddCustomAttribute[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], _External[_coconut_typevar_A_0]], other: T.Any) -> MarkupM[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
        return Append(  #84 (line in Coconut source)
            self, toMarkup(other))  #85 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    def __mempty__() -> MarkupM[(_coconut.typing.Tuple[()])]:  #89 (line in Coconut source)
        return Empty(())  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MarkupM = _coconut.class_named(_coconut_py_str('MarkupM'))(_coconut_union_MarkupM)  #48 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_Parent(_coconut.typing.Tuple['str', 'str', 'str', 'MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('tag', 'open', 'close', 'content')  #59 (line in Coconut source)
        def __new__(cls, tag: 'str', open: 'str', close: 'str', content: 'MarkupM[_coconut_typevar_A_0]'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def tag(self) -> 'str':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def open(self) -> 'str':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def close(self) -> 'str':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def content(self) -> 'MarkupM[_coconut_typevar_A_0]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_Parent(_coconut.NamedTuple("Parent", [("tag", 'str'), ("open", 'str'), ("close", 'str'), ("content", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class Parent(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Parent[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('tag', 'open', 'close', 'content')  #59 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        tag: str  #59 (line in Coconut source)
        open: str  #59 (line in Coconut source)
        close: str  #59 (line in Coconut source)
        content: MarkupM[_coconut_typevar_A_0]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, open, close, content,) = _coconut.data_field_getters(4)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #59 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #59 (line in Coconut source)
        __iter_getitem__ = None  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'open', 'close', 'content'))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_CustomParent(_coconut.typing.Tuple['ChoiceString', 'MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __match_args__ = ('tag', 'content')  #60 (line in Coconut source)
        def __new__(cls, tag: 'ChoiceString', content: 'MarkupM[_coconut_typevar_A_0]'):  #60 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def tag(self) -> 'ChoiceString':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def content(self) -> 'MarkupM[_coconut_typevar_A_0]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_CustomParent(_coconut.NamedTuple("CustomParent", [("tag", 'ChoiceString'), ("content", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class CustomParent(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_CustomParent[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('tag', 'content')  #60 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        tag: ChoiceString  #60 (line in Coconut source)
        content: MarkupM[_coconut_typevar_A_0]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, content,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #60 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #60 (line in Coconut source)
        __iter_getitem__ = None  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'content'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.Tuple['str', 'str', 'str', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __match_args__ = ('tag', 'begin', 'end', 'result')  #61 (line in Coconut source)
        def __new__(cls, tag: 'str', begin: 'str', end: 'str', result: '_coconut_typevar_A_0'):  #61 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def tag(self) -> 'str':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def begin(self) -> 'str':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def end(self) -> 'str':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("tag", 'str'), ("begin", 'str'), ("end", 'str'), ("result", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class Leaf(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Leaf[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('tag', 'begin', 'end', 'result')  #61 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        tag: str  #61 (line in Coconut source)
        begin: str  #61 (line in Coconut source)
        end: str  #61 (line in Coconut source)
        result: _coconut_typevar_A_0  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, begin, end, result,) = _coconut.data_field_getters(4)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #61 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #61 (line in Coconut source)
        __iter_getitem__ = None  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'begin', 'end', 'result'))  #61 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_CustomLeaf(_coconut.typing.Tuple['ChoiceString', 'bool', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __match_args__ = ('tag', 'close', 'result')  #62 (line in Coconut source)
        def __new__(cls, tag: 'ChoiceString', close: 'bool', result: '_coconut_typevar_A_0'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def tag(self) -> 'ChoiceString':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def close(self) -> 'bool':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_CustomLeaf(_coconut.NamedTuple("CustomLeaf", [("tag", 'ChoiceString'), ("close", 'bool'), ("result", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class CustomLeaf(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_CustomLeaf[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('tag', 'close', 'result')  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        tag: ChoiceString  #62 (line in Coconut source)
        close: bool  #62 (line in Coconut source)
        result: _coconut_typevar_A_0  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, close, result,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'close', 'result'))  #62 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_Content(_coconut.typing.Tuple['ChoiceString', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
        __match_args__ = ('string', 'result')  #63 (line in Coconut source)
        def __new__(cls, string: 'ChoiceString', result: '_coconut_typevar_A_0'):  #63 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def string(self) -> 'ChoiceString':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_Content(_coconut.NamedTuple("Content", [("string", 'ChoiceString'), ("result", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class Content(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Content[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('string', 'result')  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        string: ChoiceString  #63 (line in Coconut source)
        result: _coconut_typevar_A_0  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string, result,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #63 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #63 (line in Coconut source)
        __iter_getitem__ = None  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string', 'result'))  #63 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_fields_Comment(_coconut.typing.Tuple['ChoiceString', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('string', 'result')  #64 (line in Coconut source)
        def __new__(cls, string: 'ChoiceString', result: '_coconut_typevar_A_0'):  #64 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def string(self) -> 'ChoiceString':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields_Comment(_coconut.NamedTuple("Comment", [("string", 'ChoiceString'), ("result", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class Comment(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Comment[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('string', 'result')  #64 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        string: ChoiceString  #64 (line in Coconut source)
        result: _coconut_typevar_A_0  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string, result,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #64 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #64 (line in Coconut source)
        __iter_getitem__ = None  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string', 'result'))  #64 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_Append(_coconut.typing.Tuple['MarkupM[T.Any]', 'MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __match_args__ = ('first', 'second')  #65 (line in Coconut source)
        def __new__(cls, first: 'MarkupM[T.Any]', second: 'MarkupM[_coconut_typevar_A_0]'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def first(self) -> 'MarkupM[T.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def second(self) -> 'MarkupM[_coconut_typevar_A_0]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_Append(_coconut.NamedTuple("Append", [("first", 'MarkupM[T.Any]'), ("second", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class Append(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Append[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('first', 'second')  #65 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        first: MarkupM[T.Any]  #65 (line in Coconut source)
        second: MarkupM[_coconut_typevar_A_0]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #65 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #65 (line in Coconut source)
        __iter_getitem__ = None  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #65 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_AddAttribute(_coconut.typing.Tuple['str', 'str', 'ChoiceString', 'MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __match_args__ = ('name', 'key', 'value', 'markup')  #66 (line in Coconut source)
        def __new__(cls, name: 'str', key: 'str', value: 'ChoiceString', markup: 'MarkupM[_coconut_typevar_A_0]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def name(self) -> 'str':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def key(self) -> 'str':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def value(self) -> 'ChoiceString':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def markup(self) -> 'MarkupM[_coconut_typevar_A_0]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_AddAttribute(_coconut.NamedTuple("AddAttribute", [("name", 'str'), ("key", 'str'), ("value", 'ChoiceString'), ("markup", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class AddAttribute(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_AddAttribute[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('name', 'key', 'value', 'markup')  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        name: str  #66 (line in Coconut source)
        key: str  #66 (line in Coconut source)
        value: ChoiceString  #66 (line in Coconut source)
        markup: MarkupM[_coconut_typevar_A_0]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, key, value, markup,) = _coconut.data_field_getters(4)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #66 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #66 (line in Coconut source)
        __iter_getitem__ = None  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'key', 'value', 'markup'))  #66 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_AddCustomAttribute(_coconut.typing.Tuple['ChoiceString', 'ChoiceString', 'MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #67 (line in Coconut source)
        __match_args__ = ('key', 'value', 'markup')  #67 (line in Coconut source)
        def __new__(cls, key: 'ChoiceString', value: 'ChoiceString', markup: 'MarkupM[_coconut_typevar_A_0]'):  #67 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def key(self) -> 'ChoiceString':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def value(self) -> 'ChoiceString':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def markup(self) -> 'MarkupM[_coconut_typevar_A_0]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_AddCustomAttribute(_coconut.NamedTuple("AddCustomAttribute", [("key", 'ChoiceString'), ("value", 'ChoiceString'), ("markup", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class AddCustomAttribute(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_AddCustomAttribute[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('key', 'value', 'markup')  #67 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        key: ChoiceString  #67 (line in Coconut source)
        value: ChoiceString  #67 (line in Coconut source)
        markup: MarkupM[_coconut_typevar_A_0]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value, markup,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #67 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #67 (line in Coconut source)
        __iter_getitem__ = None  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value', 'markup'))  #67 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_Empty(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __match_args__ = ('result',)  #68 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_0'):  #68 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_Empty(_coconut.NamedTuple("Empty", [("result", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class Empty(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields_Empty[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('result',)  #68 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        result: _coconut_typevar_A_0  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #68 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #68 (line in Coconut source)
        __iter_getitem__ = None  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #68 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields__External(_coconut.typing.Tuple['MarkupM[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
        __match_args__ = ('markup',)  #69 (line in Coconut source)
        def __new__(cls, markup: 'MarkupM[_coconut_typevar_A_0]'):  #69 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def markup(self) -> 'MarkupM[_coconut_typevar_A_0]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields__External(_coconut.NamedTuple("_External", [("markup", 'MarkupM[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class _External(_coconut_union_MarkupM[_coconut_typevar_A_0], _coconut_data_fields__External[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('markup',)  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        markup: MarkupM[_coconut_typevar_A_0]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (markup,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #69 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #69 (line in Coconut source)
        __iter_getitem__ = None  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('markup',))  #69 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    MarkupM: _coconut.typing.TypeAlias = _coconut.typing.Union[Parent[_coconut_typevar_A_0], CustomParent[_coconut_typevar_A_0], Leaf[_coconut_typevar_A_0], CustomLeaf[_coconut_typevar_A_0], Content[_coconut_typevar_A_0], Comment[_coconut_typevar_A_0], Append[_coconut_typevar_A_0], AddAttribute[_coconut_typevar_A_0], AddCustomAttribute[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], _External[_coconut_typevar_A_0]]  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_MarkupM.__union_variants__ = (Parent, CustomParent, Leaf, CustomLeaf, Content, Comment, Append, AddAttribute, AddCustomAttribute, Empty, _External)  #48 (line in Coconut source)
    _coconut_union_MarkupM.__union__ = _coconut_union_MarkupM  #48 (line in Coconut source)
    MarkupM = _coconut_union_MarkupM  #48 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    Markup = _coconut.TypeAliasType("Markup", 'MarkupM[(_coconut.typing.Tuple[()])]')  # type: _coconut.typing.TypeAlias  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    Markup = _coconut_type_alias('Markup', 'MarkupM[(_coconut.typing.Tuple[()])]', _coconut.globals())  #92 (line in Coconut source)



class Attribute(_coconut.NamedTuple("Attribute", [("func", '_coconut.typing.Callable[[Markup], Markup]')])):  #95 (line in Coconut source)
    """
    newtype Attribute
    -- something to add to an element with (!); a Monoid
    """  #99 (line in Coconut source)

    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('func',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        func: _coconut.typing.Callable[[Markup], Markup]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

    def __mappend__(self, other: Attribute) -> Attribute:  #101 (line in Coconut source)
        return Attribute(  #101 (line in Coconut source)
            _coconut_base_compose(self.func, (other.func, 0, False)))  #102 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    def __mempty__() -> Attribute:  #106 (line in Coconut source)
        return Attribute(ident)  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #106 (line in Coconut source)

class AttributeValue(_coconut.NamedTuple("AttributeValue", [("string", 'ChoiceString')])):  #109 (line in Coconut source)
    """
    newtype AttributeValue
    -- a Monoid. Functions that take one also take a str, or anything else
    --  that toValue does
    """  #114 (line in Coconut source)

    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('string',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        string: ChoiceString  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

    def __mappend__(self, other: T.Any) -> AttributeValue:  #116 (line in Coconut source)
        return AttributeValue(  #116 (line in Coconut source)
            AppendChoiceString(self.string, toValue(other).string))  #117 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    def __mempty__() -> AttributeValue:  #121 (line in Coconut source)
        return AttributeValue(EmptyChoiceString())  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #121 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    Tag = _coconut.TypeAliasType("Tag", 'str')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    Tag = _coconut_type_alias('Tag', 'str', _coconut.globals())  #124 (line in Coconut source)



if TYPE_CHECKING:  #127 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def markupValue(m: MarkupM[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #127 (line in Coconut source)
        """The result of some markup."""  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(m, Parent) or _coconut.isinstance(m, CustomParent) or _coconut.isinstance(m, Append) or _coconut.isinstance(m, _External) or _coconut.isinstance(m, AddAttribute) or _coconut.isinstance(m, AddCustomAttribute) or _coconut.isinstance(m, Leaf) or _coconut.isinstance(m, CustomLeaf) or _coconut.isinstance(m, Content) or _coconut.isinstance(m, Comment) or _coconut.isinstance(m, Empty):  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(m)  #127 (line in Coconut source)
        if (_coconut.isinstance(m, Parent) or _coconut.isinstance(m, CustomParent) or _coconut.isinstance(m, Append) or _coconut.isinstance(m, _External)):  #130 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #130 (line in Coconut source)
            return markupValue(_coconut_case_m_0)  #131 (line in Coconut source)
        if (_coconut.isinstance(m, AddAttribute) or _coconut.isinstance(m, AddCustomAttribute)):  #132 (line in Coconut source)
            _coconut_case_m_1 = _coconut_sentinel  #132 (line in Coconut source)
            return markupValue(_coconut_case_m_1)  #132 (line in Coconut source)
        if (_coconut.isinstance(m, Leaf) or _coconut.isinstance(m, CustomLeaf)):  #133 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #133 (line in Coconut source)
            return _coconut_case_x_0  #133 (line in Coconut source)
        if (_coconut.isinstance(m, Content) or _coconut.isinstance(m, Comment) or _coconut.isinstance(m, Empty)):  #134 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #134 (line in Coconut source)
            return _coconut_case_x_1  #134 (line in Coconut source)


        # Values as markup, and as attributes' values:


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('1 m')  #127 (line in Coconut source)
    def markupValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """The result of some markup."""  #127 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #127 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #127 (line in Coconut source)
        while True:  #127 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)
                    if not _coconut_match_check_0:  #130 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, Parent):  #130 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Parent, 'Parent', 4)  #130 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_1[3]  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        if _coconut_match_check_0:  #130 (line in Coconut source)
                            m = _coconut_match_set_name_m  #130 (line in Coconut source)

                    if not _coconut_match_check_0:  #130 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0  #130 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, CustomParent):  #130 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, CustomParent, 'CustomParent', 2)  #130 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #130 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_3[1]  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        if _coconut_match_check_0:  #130 (line in Coconut source)
                            m = _coconut_match_set_name_m  #130 (line in Coconut source)

                    if not _coconut_match_check_0:  #130 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_0  #130 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Append):  #130 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Append, 'Append', 2)  #130 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #130 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_5[1]  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        if _coconut_match_check_0:  #130 (line in Coconut source)
                            m = _coconut_match_set_name_m  #130 (line in Coconut source)

                    if not _coconut_match_check_0:  #130 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_0  #130 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, _External):  #130 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, _External, '_External', 1)  #130 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #130 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_7[0]  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                        if _coconut_match_check_0:  #130 (line in Coconut source)
                            m = _coconut_match_set_name_m  #130 (line in Coconut source)

                if _coconut_match_check_0:  #130 (line in Coconut source)

                    try:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = markupValue is _coconut_recursive_func_0  #131 (line in Coconut source)
                    except _coconut.NameError:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = False  #131 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #131 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m)  #131 (line in Coconut source)
                        continue  #131 (line in Coconut source)
                    else:  #131 (line in Coconut source)
                        return _coconut_tail_call_of(markupValue)(m)  #131 (line in Coconut source)


            if not _coconut_match_check_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)
                    if not _coconut_match_check_0:  #132 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, AddAttribute):  #132 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, AddAttribute, 'AddAttribute', 4)  #132 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #132 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_9[3]  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                        if _coconut_match_check_0:  #132 (line in Coconut source)
                            m = _coconut_match_set_name_m  #132 (line in Coconut source)

                    if not _coconut_match_check_0:  #132 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8  #132 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, AddCustomAttribute):  #132 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, AddCustomAttribute, 'AddCustomAttribute', 3)  #132 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #132 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_11[2]  #132 (line in Coconut source)
                                _coconut_match_check_0 = True  #132 (line in Coconut source)
                        if _coconut_match_check_0:  #132 (line in Coconut source)
                            m = _coconut_match_set_name_m  #132 (line in Coconut source)

                if _coconut_match_check_0:  #132 (line in Coconut source)

                    try:  #132 (line in Coconut source)
                        _coconut_tre_check_0 = markupValue is _coconut_recursive_func_0  #132 (line in Coconut source)
                    except _coconut.NameError:  #132 (line in Coconut source)
                        _coconut_tre_check_0 = False  #132 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #132 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(m)  #132 (line in Coconut source)
                        continue  #132 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        return _coconut_tail_call_of(markupValue)(m)  #132 (line in Coconut source)


            if not _coconut_match_check_0:  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    _coconut_match_check_0 = False  #133 (line in Coconut source)
                    if not _coconut_match_check_0:  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Leaf):  #133 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Leaf, 'Leaf', 4)  #133 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13[3]  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                        if _coconut_match_check_0:  #133 (line in Coconut source)
                            x = _coconut_match_set_name_x  #133 (line in Coconut source)

                    if not _coconut_match_check_0:  #133 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, CustomLeaf):  #133 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, CustomLeaf, 'CustomLeaf', 3)  #133 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_15[2]  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                        if _coconut_match_check_0:  #133 (line in Coconut source)
                            x = _coconut_match_set_name_x  #133 (line in Coconut source)

                if _coconut_match_check_0:  #133 (line in Coconut source)

                    return x  #133 (line in Coconut source)

            if not _coconut_match_check_0:  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
                if _coconut_match_check_0:  #134 (line in Coconut source)
                    _coconut_match_check_0 = False  #134 (line in Coconut source)
                    if not _coconut_match_check_0:  #134 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Content):  #134 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Content, 'Content', 2)  #134 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #134 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[1]  #134 (line in Coconut source)
                                _coconut_match_check_0 = True  #134 (line in Coconut source)
                        if _coconut_match_check_0:  #134 (line in Coconut source)
                            x = _coconut_match_set_name_x  #134 (line in Coconut source)

                    if not _coconut_match_check_0:  #134 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16  #134 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Comment):  #134 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Comment, 'Comment', 2)  #134 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #134 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_19[1]  #134 (line in Coconut source)
                                _coconut_match_check_0 = True  #134 (line in Coconut source)
                        if _coconut_match_check_0:  #134 (line in Coconut source)
                            x = _coconut_match_set_name_x  #134 (line in Coconut source)

                    if not _coconut_match_check_0:  #134 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_16  #134 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, Empty):  #134 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, Empty, 'Empty', 1)  #134 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #134 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_21[0]  #134 (line in Coconut source)
                                _coconut_match_check_0 = True  #134 (line in Coconut source)
                        if _coconut_match_check_0:  #134 (line in Coconut source)
                            x = _coconut_match_set_name_x  #134 (line in Coconut source)

                if _coconut_match_check_0:  #134 (line in Coconut source)

                    return x  #134 (line in Coconut source)






            if _coconut_match_check_0 is False:  #127 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def markupValue[A]', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)
            return None  #127 (line in Coconut source)

    _coconut_recursive_func_0 = markupValue  #127 (line in Coconut source)



if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def asMarkup(x: T.Any) -> MarkupM[T.Any]:  #140 (line in Coconut source)
        """A str or a placeholder (pure(x), mempty) as the markup it stands for."""  #140 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut.isinstance(x, Pure):  #143 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Pure)(x))[0]  #143 (line in Coconut source)
            return Empty(_coconut_case_x_2)  #143 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #144 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #144 (line in Coconut source)
            return Empty(())  #144 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #145 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #145 (line in Coconut source)
            _coconut_case_x_3 = x  #145 (line in Coconut source)
            return _coconut_case_x_3.resolve_as(Empty(()))  #145 (line in Coconut source)
        return toMarkup(x)  #146 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'MarkupM[T.Any]'})  #140 (line in Coconut source)
    def asMarkup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
        """A str or a placeholder (pure(x), mempty) as the markup it stands for."""  #140 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #143 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #143 (line in Coconut source)
                        _coconut_match_check_1 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, Pure, 'Pure', 1, ())  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                x = _coconut_match_set_name_x  #143 (line in Coconut source)

                return Empty(x)  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Mempty):  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)

                return Empty(())  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, Polymorphic):  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                x = _coconut_match_set_name_x  #145 (line in Coconut source)

                return _coconut_tail_call_of(x.resolve_as)(Empty(()))  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)

                return _coconut_tail_call_of(toMarkup)(x)  #146 (line in Coconut source)



        if not _coconut_match_check_1:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asMarkup', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #140 (line in Coconut source)




if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def toMarkup(x: T.Any) -> Markup:  #149 (line in Coconut source)
        """
    toMarkup :: ToMarkup a => a -> Markup
    -- a string is escaped: toMarkup("a < b") is a &lt; b. Numbers and
    --  Bools are shown, and a list of markup is joined together.
    """  #149 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #156 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #156 (line in Coconut source)
            m = x  #156 (line in Coconut source)
            return m  #156 (line in Coconut source)
        if _coconut.isinstance(x, str):  #157 (line in Coconut source)
            s = x  #157 (line in Coconut source)
            return string(s)  #157 (line in Coconut source)
        _coconut_case_x_4 = x  #158 (line in Coconut source)
        if (defines)(_coconut_case_x_4, "__toMarkup__"):  #158 (line in Coconut source)
            return method(_coconut_case_x_4, "__toMarkup__")()  #158 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #159 (line in Coconut source)
            b = _coconut_sentinel  #159 (line in Coconut source)
            return textBuilder(b)  #159 (line in Coconut source)
        _coconut_case_item_0 = x  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #160 (line in Coconut source)
            return string(show(_coconut_case_x_5))  #160 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #161 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #161 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #161 (line in Coconut source)
            return asMarkup(_coconut_case_x_6)  #161 (line in Coconut source)
        _coconut_case_item_1 = x  #162 (line in Coconut source)
        if _coconut.bool():  #162 (line in Coconut source)
            xs = _coconut_sentinel  #162 (line in Coconut source)
            if (is_collection)(xs):  #162 (line in Coconut source)
                return reduce(Append, map(toMarkup, xs), Empty(()))  #163 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #164 (line in Coconut source)
        return noInstance("ToMarkup", _coconut_case_x_7)  #164 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Markup'})  #149 (line in Coconut source)
    def toMarkup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    toMarkup :: ToMarkup a => a -> Markup
    -- a string is escaped: toMarkup("a < b") is a &lt; b. Numbers and
    --  Bools are shown, and a list of markup is joined together.
    """  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #156 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_26, MarkupM):  #156 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_26  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                m = _coconut_match_set_name_m  #156 (line in Coconut source)

                return m  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #157 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_27, str):  #157 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_27  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                s = _coconut_match_set_name_s  #157 (line in Coconut source)

                return _coconut_tail_call_of(string)(s)  #157 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)
                x = _coconut_match_set_name_x  #158 (line in Coconut source)
                if (defines)(x, "__toMarkup__"):  #158 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toMarkup__"))()  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_2 = False  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #159 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, Builder):  #159 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_29  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                b = _coconut_match_set_name_b  #159 (line in Coconut source)

                return _coconut_tail_call_of(textBuilder)(b)  #159 (line in Coconut source)

        if not _coconut_match_check_2:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_30, (bool, int, float)):  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_2 = True  #160 (line in Coconut source)
            if _coconut_match_check_2:  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                return _coconut_tail_call_of(string)(show(x))  #160 (line in Coconut source)

        if not _coconut_match_check_2:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, Polymorphic):  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_match_check_2:  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return _coconut_tail_call_of(asMarkup)(x)  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #162 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, (_builtins.list, tuple, map)):  #162 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_32  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #162 (line in Coconut source)
                if (is_collection)(xs):  #162 (line in Coconut source)

                    return reduce(Append, map(toMarkup, xs), Empty(()))  #163 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_2 = False  #162 (line in Coconut source)

        if not _coconut_match_check_2:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_2 = True  #164 (line in Coconut source)
            if _coconut_match_check_2:  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  #164 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToMarkup", x)  #164 (line in Coconut source)



        if _coconut_match_check_2 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toMarkup', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def preEscapedToMarkup(x: T.Any) -> Markup:  #167 (line in Coconut source)
        """
    preEscapedToMarkup :: ToMarkup a => a -> Markup
    -- a string is taken to be markup already
    """  #167 (line in Coconut source)

        if _coconut.isinstance(x, str):  #173 (line in Coconut source)
            s = x  #173 (line in Coconut source)
            return preEscapedString(s)  #173 (line in Coconut source)
        _coconut_case_x_8 = x  #174 (line in Coconut source)
        if (defines)(_coconut_case_x_8, "__preEscapedToMarkup__"):  #174 (line in Coconut source)
            return method(_coconut_case_x_8, "__preEscapedToMarkup__")()  #175 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #176 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #176 (line in Coconut source)
            b = _coconut_sentinel  #176 (line in Coconut source)
            return preEscapedTextBuilder(b)  #176 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #177 (line in Coconut source)
        return toMarkup(_coconut_case_x_9)  #177 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Markup'})  #167 (line in Coconut source)
    def preEscapedToMarkup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    preEscapedToMarkup :: ToMarkup a => a -> Markup
    -- a string is taken to be markup already
    """  #167 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_3:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #173 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_34, str):  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_34  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_3 = True  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                s = _coconut_match_set_name_s  #173 (line in Coconut source)

                return _coconut_tail_call_of(preEscapedString)(s)  #173 (line in Coconut source)

        if not _coconut_match_check_3:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_3 = True  #174 (line in Coconut source)
            if _coconut_match_check_3:  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                if (defines)(x, "__preEscapedToMarkup__"):  #174 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__preEscapedToMarkup__"))()  #175 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_3 = False  #174 (line in Coconut source)

        if not _coconut_match_check_3:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #176 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_36, Builder):  #176 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_36  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_3 = True  #176 (line in Coconut source)
            if _coconut_match_check_3:  #176 (line in Coconut source)
                b = _coconut_match_set_name_b  #176 (line in Coconut source)

                return _coconut_tail_call_of(preEscapedTextBuilder)(b)  #176 (line in Coconut source)

        if not _coconut_match_check_3:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_3 = True  #177 (line in Coconut source)
            if _coconut_match_check_3:  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)

                return _coconut_tail_call_of(toMarkup)(x)  #177 (line in Coconut source)



        if _coconut_match_check_3 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def preEscapedToMarkup', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def toValue(x: T.Any) -> AttributeValue:  #180 (line in Coconut source)
        """
    toValue :: ToValue a => a -> AttributeValue
    """  #180 (line in Coconut source)

        if _coconut.isinstance(x, AttributeValue):  #185 (line in Coconut source)
            value = x  #185 (line in Coconut source)
            return value  #185 (line in Coconut source)
        if _coconut.isinstance(x, str):  #186 (line in Coconut source)
            s = x  #186 (line in Coconut source)
            return stringValue(s)  #186 (line in Coconut source)
        _coconut_case_x_10 = x  #187 (line in Coconut source)
        if (defines)(_coconut_case_x_10, "__toValue__"):  #187 (line in Coconut source)
            return method(_coconut_case_x_10, "__toValue__")()  #187 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #188 (line in Coconut source)
            b = _coconut_sentinel  #188 (line in Coconut source)
            return textBuilderValue(b)  #188 (line in Coconut source)
        _coconut_case_item_2 = x  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #189 (line in Coconut source)
            return stringValue(show(_coconut_case_x_11))  #189 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #190 (line in Coconut source)
            return AttributeValue(EmptyChoiceString())  #190 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #191 (line in Coconut source)
        return noInstance("ToValue", _coconut_case_x_12)  #191 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'AttributeValue'})  #180 (line in Coconut source)
    def toValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
        """
    toValue :: ToValue a => a -> AttributeValue
    """  #180 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_4:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #185 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_38, AttributeValue):  #185 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_38  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_4 = True  #185 (line in Coconut source)
            if _coconut_match_check_4:  #185 (line in Coconut source)
                value = _coconut_match_set_name_value  #185 (line in Coconut source)

                return value  #185 (line in Coconut source)

        if not _coconut_match_check_4:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #186 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_39, str):  #186 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_39  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_4 = True  #186 (line in Coconut source)
            if _coconut_match_check_4:  #186 (line in Coconut source)
                s = _coconut_match_set_name_s  #186 (line in Coconut source)

                return _coconut_tail_call_of(stringValue)(s)  #186 (line in Coconut source)

        if not _coconut_match_check_4:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #187 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_4 = True  #187 (line in Coconut source)
            if _coconut_match_check_4:  #187 (line in Coconut source)
                x = _coconut_match_set_name_x  #187 (line in Coconut source)
                if (defines)(x, "__toValue__"):  #187 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toValue__"))()  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_4 = False  #187 (line in Coconut source)

        if not _coconut_match_check_4:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #188 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, Builder):  #188 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_41  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_4 = True  #188 (line in Coconut source)
            if _coconut_match_check_4:  #188 (line in Coconut source)
                b = _coconut_match_set_name_b  #188 (line in Coconut source)

                return _coconut_tail_call_of(textBuilderValue)(b)  #188 (line in Coconut source)

        if not _coconut_match_check_4:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_42, (bool, int, float)):  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_4 = True  #189 (line in Coconut source)
            if _coconut_match_check_4:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return _coconut_tail_call_of(stringValue)(show(x))  #189 (line in Coconut source)

        if not _coconut_match_check_4:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Mempty):  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_4 = True  #190 (line in Coconut source)
            if _coconut_match_check_4:  #190 (line in Coconut source)

                return AttributeValue(EmptyChoiceString())  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_4 = True  #191 (line in Coconut source)
            if _coconut_match_check_4:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToValue", x)  #191 (line in Coconut source)



        if _coconut_match_check_4 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toValue', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def preEscapedToValue(x: T.Any) -> AttributeValue:  #194 (line in Coconut source)
        """
    preEscapedToValue :: ToValue a => a -> AttributeValue
    """  #194 (line in Coconut source)

        if _coconut.isinstance(x, str):  #199 (line in Coconut source)
            s = x  #199 (line in Coconut source)
            return preEscapedStringValue(s)  #199 (line in Coconut source)
        _coconut_case_x_13 = x  #200 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__preEscapedToValue__"):  #200 (line in Coconut source)
            return method(_coconut_case_x_13, "__preEscapedToValue__")()  #201 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Builder, _coconut.typing.cast(Builder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #202 (line in Coconut source)
            b = _coconut_sentinel  #202 (line in Coconut source)
            return preEscapedTextBuilderValue(b)  #202 (line in Coconut source)
        _coconut_case_x_14 = _coconut_sentinel  #203 (line in Coconut source)
        return toValue(_coconut_case_x_14)  #203 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'AttributeValue'})  #194 (line in Coconut source)
    def preEscapedToValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """
    preEscapedToValue :: ToValue a => a -> AttributeValue
    """  #194 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_5:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #199 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_44, str):  #199 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_44  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_5 = True  #199 (line in Coconut source)
            if _coconut_match_check_5:  #199 (line in Coconut source)
                s = _coconut_match_set_name_s  #199 (line in Coconut source)

                return _coconut_tail_call_of(preEscapedStringValue)(s)  #199 (line in Coconut source)

        if not _coconut_match_check_5:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #200 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_45  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_5 = True  #200 (line in Coconut source)
            if _coconut_match_check_5:  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)
                if (defines)(x, "__preEscapedToValue__"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__preEscapedToValue__"))()  #201 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_5 = False  #200 (line in Coconut source)

        if not _coconut_match_check_5:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #202 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_46, Builder):  #202 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_46  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_5 = True  #202 (line in Coconut source)
            if _coconut_match_check_5:  #202 (line in Coconut source)
                b = _coconut_match_set_name_b  #202 (line in Coconut source)

                return _coconut_tail_call_of(preEscapedTextBuilderValue)(b)  #202 (line in Coconut source)

        if not _coconut_match_check_5:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_5 = True  #203 (line in Coconut source)
            if _coconut_match_check_5:  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return _coconut_tail_call_of(toValue)(x)  #203 (line in Coconut source)



        if _coconut_match_check_5 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def preEscapedToValue', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




def is_collection(xs: T.Any) -> bool:  #206 (line in Coconut source)
    """Whether xs is a list, rather than a data type's value."""  #207 (line in Coconut source)
    return not ((_coconut.isinstance)(xs, tuple)) or type(xs) is tuple  #208 (line in Coconut source)


# Elements and attributes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_collection)  #206 (line in Coconut source)


def element(tag: str) -> _coconut.typing.Callable[..., Markup]:  #214 (line in Coconut source)
    """
    The function that makes a kind of element, which takes what's inside it, as
    any number of things that toMarkup takes. Attributes can be among those too:
    p(class_("note"), "Hello, ", em("you")).
    """  #219 (line in Coconut source)
    return lambda *children: _with_children(  #220 (line in Coconut source)
        lambda content: Parent(tag, "<" + tag, f"</{tag}>", content), children)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #214 (line in Coconut source)


def external_element(tag: str) -> _coconut.typing.Callable[..., Markup]:  #225 (line in Coconut source)
    """Like element, for a <script> or <style>, where nothing is escaped."""  #226 (line in Coconut source)
    return lambda *children: _with_children(  #227 (line in Coconut source)
        lambda content: Parent(tag, "<" + tag, f"</{tag}>", external(content)), children)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(external_element)  #225 (line in Coconut source)


def leaf(tag: str, closing: bool) -> Markup:  #232 (line in Coconut source)
    """An element with nothing in it: <br>, or <br /> if it's closing."""  #233 (line in Coconut source)
    return Leaf(tag, "<" + tag, " />" if closing else ">", ())  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaf)  #232 (line in Coconut source)


def _with_children(make: _coconut.typing.Callable[[Markup], Markup], children: T.Tuple[T.Any, ...]) -> Markup:  #237 (line in Coconut source)
    _coconut_where_contents_0 = [x for x in children if not ((_coconut.isinstance)(x, Attribute))]  #243 (line in Coconut source)


    return reduce(  #238 (line in Coconut source)
        (_coconut_op_U21),  #239 (line in Coconut source)
        [x for x in children if (_coconut.isinstance)(x, Attribute)],  #240 (line in Coconut source)
        make(toMarkup(_coconut_where_contents_0[0] if len(_coconut_where_contents_0) == 1 else _coconut_where_contents_0)))  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_children)  #237 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def customParent(tag: Tag, *children: T.Any) -> Markup:  #246 (line in Coconut source)
    """
    customParent :: Tag -> Markup -> Markup
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(_with_children)(lambda content: CustomParent(Static(tag), content), children)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customParent)  #246 (line in Coconut source)


def customLeaf(tag: Tag, close: bool) -> Markup:  #253 (line in Coconut source)
    """
    customLeaf :: Tag -> Bool -> Markup
    -- an element with nothing in it, which ends with a slash if close
    """  #257 (line in Coconut source)
    return CustomLeaf(Static(tag), close, ())  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customLeaf)  #253 (line in Coconut source)


def attribute(rawKey: Tag, key: Tag, value: T.Any) -> Attribute:  #261 (line in Coconut source)
    """
    attribute :: Tag -> Tag -> AttributeValue -> Attribute
    -- key is the start of the attribute: attribute("id", " id=\\"", "x")
    """  #265 (line in Coconut source)
    _coconut_where_contents_1 = toValue(value).string  #267 (line in Coconut source)


    return Attribute(lambda markup: AddAttribute(rawKey, key, _coconut_where_contents_1, markup))  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(attribute)  #261 (line in Coconut source)


def attribute_(name: str) -> _coconut.typing.Callable[[T.Any], Attribute]:  #270 (line in Coconut source)
    """The function that makes a kind of attribute, from anything that toValue takes."""  #271 (line in Coconut source)
    return _coconut_partial(attribute, name, f' {name}="')  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attribute_)  #270 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def dataAttribute(tag: Tag, value: T.Any) -> Attribute:  #275 (line in Coconut source)
    """
    dataAttribute :: Tag -> AttributeValue -> Attribute
    -- dataAttribute("foo", "bar") is data-foo="bar"
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(customAttribute)("data-" + tag, value)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataAttribute)  #275 (line in Coconut source)


def customAttribute(tag: Tag, value: T.Any) -> Attribute:  #283 (line in Coconut source)
    """
    customAttribute :: Tag -> AttributeValue -> Attribute
    """  #286 (line in Coconut source)
    _coconut_where_contents_2 = toValue(value).string  #288 (line in Coconut source)


    return Attribute(lambda markup: AddCustomAttribute(Static(tag), _coconut_where_contents_2, markup))  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(customAttribute)  #283 (line in Coconut source)


if TYPE_CHECKING:  #291 (line in Coconut source)
    @_coconut.typing.overload  #291 (line in Coconut source)
    def _coconut_op_U21(h: Markup, attr: Attribute) -> Markup:  #291 (line in Coconut source)
        """
    (!) :: Attributable h => h -> Attribute -> h
    -- adds an attribute to an element, or to the function that makes it:
    --  (p ! class_("note"))("Hello")
    """  #291 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(h, _coconut_case_instance_9) and _coconut.isinstance(attr, Attribute):  #299 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Markup, None)), MarkupM) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))), _coconut.typing.cast(Markup, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
            m = h  #299 (line in Coconut source)
            func = attr.func  #299 (line in Coconut source)
            return T.cast(T.Any, func(m))  #299 (line in Coconut source)
        raise _coconut.NotImplementedError  #300 (line in Coconut source)
    @_coconut.typing.overload  #291 (line in Coconut source)
    def _coconut_op_U21(h: _coconut.typing.Callable[..., Markup], attr: Attribute) -> _coconut.typing.Callable[..., Markup]:  #291 (line in Coconut source)
        """
    (!) :: Attributable h => h -> Attribute -> h
    -- adds an attribute to an element, or to the function that makes it:
    --  (p ! class_("note"))("Hello")
    """  #291 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(h, _coconut_case_instance_10) and _coconut.isinstance(attr, Attribute):  #299 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., Markup], None)), MarkupM) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None))), _coconut.typing.cast(_coconut.typing.Callable[..., Markup], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Markup, None)), MarkupM) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Markup, None)), _coconut.instance_of(MarkupM, _coconut.typing.cast(MarkupM, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
            m = h  #299 (line in Coconut source)
            func = attr.func  #299 (line in Coconut source)
            return T.cast(T.Any, func(m))  #299 (line in Coconut source)
        raise _coconut.NotImplementedError  #300 (line in Coconut source)
    def _coconut_op_U21(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
        """
    (!) :: Attributable h => h -> Attribute -> h
    -- adds an attribute to an element, or to the function that makes it:
    --  (p ! class_("note"))("Hello")
    """  #291 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #291 (line in Coconut source)
else:  #291 (line in Coconut source)
    @_coconut_match_params(('2 m, _coconut_match_arg_1', '0 make, attr'))  #291 (line in Coconut source)
    def _coconut_op_U21(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #291 (line in Coconut source)
        """
    (!) :: Attributable h => h -> Attribute -> h
    -- adds an attribute to an element, or to the function that makes it:
    --  (p ! class_("note"))("Hello")
    """  #291 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #291 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #291 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #291 (line in Coconut source)
        if not _coconut_match_check_6:  #299 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #299 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], MarkupM):  #299 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_args[0]  #299 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #299 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, Attribute):  #299 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Attribute and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Attribute, 'Attribute', 1)  #299 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #299 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_49[0]  #299 (line in Coconut source)
                            if not _coconut_match_kwargs:  #299 (line in Coconut source)
                                _coconut_match_check_6 = True  #299 (line in Coconut source)
            if _coconut_match_check_6:  #299 (line in Coconut source)
                m = _coconut_match_set_name_m  #299 (line in Coconut source)
                func = _coconut_match_set_name_func  #299 (line in Coconut source)

                return T.cast(T.Any, func(m))  #299 (line in Coconut source)

        if not _coconut_match_check_6:  #300 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("make" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("attr" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("make")  #300 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("attr")  #300 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_match_temp_50  #300 (line in Coconut source)
                _coconut_match_set_name_attr = _coconut_match_temp_51  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_6 = True  #300 (line in Coconut source)
            if _coconut_match_check_6:  #300 (line in Coconut source)
                make = _coconut_match_set_name_make  #300 (line in Coconut source)
                attr = _coconut_match_set_name_attr  #300 (line in Coconut source)

                return T.cast(  #300 (line in Coconut source)
                    T.Any, lambda *children: (_coconut_op_U21)(T.cast(T.Any, make)(*children), attr))  #301 (line in Coconut source)



        if _coconut_match_check_6 is False:  #291 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def (!)', _coconut_match_args, _coconut_match_kwargs)  #291 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def _coconut_op_U21_U3f(h: T.Any, attr: (_coconut.typing.Tuple[bool, Attribute])) -> T.Any:  #305 (line in Coconut source)
    """
    (!?) :: Attributable h => h -> (Bool, Attribute) -> h
    -- adds an attribute if the condition is True: img !? (big, width("800"))
    """  #309 (line in Coconut source)
    if attr[0]:  #310 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U21))(h, attr[1])  #310 (line in Coconut source)
    return h  #310 (line in Coconut source)


# Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3f)  #305 (line in Coconut source)


def string(s: str) -> Markup:  #316 (line in Coconut source)
    """
    string :: String -> Markup
    -- text, which is escaped
    """  #320 (line in Coconut source)
    return Content(String(s), ())  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #316 (line in Coconut source)


def preEscapedString(s: str) -> Markup:  #324 (line in Coconut source)
    """
    preEscapedString :: String -> Markup
    """  #327 (line in Coconut source)
    return Content(PreEscaped(String(s)), ())  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preEscapedString)  #324 (line in Coconut source)


text = string  #331 (line in Coconut source)
lazyText = string  #332 (line in Coconut source)
preEscapedText = preEscapedString  #333 (line in Coconut source)
preEscapedLazyText = preEscapedString  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def textBuilder(builder: Builder) -> Markup:  #337 (line in Coconut source)
    """
    textBuilder :: Builder -> Markup
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(string)(toLazyText(builder))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBuilder)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def preEscapedTextBuilder(builder: Builder) -> Markup:  #344 (line in Coconut source)
    """
    preEscapedTextBuilder :: Builder -> Markup
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(preEscapedString)(toLazyText(builder))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preEscapedTextBuilder)  #344 (line in Coconut source)


def unsafeByteString(b: bytes) -> Markup:  #351 (line in Coconut source)
    """
    unsafeByteString :: ByteString -> Markup
    -- puts bytes in as they are, without escaping them
    """  #355 (line in Coconut source)
    return Content(ByteString(b), ())  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeByteString)  #351 (line in Coconut source)


unsafeLazyByteString = unsafeByteString  #359 (line in Coconut source)


def stringComment(s: str) -> Markup:  #362 (line in Coconut source)
    """
    stringComment :: String -> Markup
    -- <!-- s -->, where nothing in s is escaped, so it shouldn't have a --> in it
    """  #366 (line in Coconut source)
    return Comment(PreEscaped(String(s)), ())  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringComment)  #362 (line in Coconut source)


textComment = stringComment  #370 (line in Coconut source)
lazyTextComment = stringComment  #371 (line in Coconut source)


def unsafeByteStringComment(b: bytes) -> Markup:  #374 (line in Coconut source)
    """
    unsafeByteStringComment :: ByteString -> Markup
    """  #377 (line in Coconut source)
    return Comment(PreEscaped(ByteString(b)), ())  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeByteStringComment)  #374 (line in Coconut source)


unsafeLazyByteStringComment = unsafeByteStringComment  #381 (line in Coconut source)


def stringTag(s: str) -> Tag:  #384 (line in Coconut source)
    """
    stringTag :: String -> Tag
    -- a Tag is just a str here
    """  #388 (line in Coconut source)
    return s  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringTag)  #384 (line in Coconut source)


textTag = stringTag  #392 (line in Coconut source)


def stringValue(s: str) -> AttributeValue:  #395 (line in Coconut source)
    """
    stringValue :: String -> AttributeValue
    """  #398 (line in Coconut source)
    return AttributeValue(String(s))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringValue)  #395 (line in Coconut source)


def preEscapedStringValue(s: str) -> AttributeValue:  #402 (line in Coconut source)
    """
    preEscapedStringValue :: String -> AttributeValue
    """  #405 (line in Coconut source)
    return AttributeValue(PreEscaped(String(s)))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preEscapedStringValue)  #402 (line in Coconut source)


textValue = stringValue  #409 (line in Coconut source)
lazyTextValue = stringValue  #410 (line in Coconut source)
preEscapedTextValue = preEscapedStringValue  #411 (line in Coconut source)
preEscapedLazyTextValue = preEscapedStringValue  #412 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def textBuilderValue(builder: Builder) -> AttributeValue:  #415 (line in Coconut source)
    """
    textBuilderValue :: Builder -> AttributeValue
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(stringValue)(toLazyText(builder))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textBuilderValue)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def preEscapedTextBuilderValue(builder: Builder) -> AttributeValue:  #422 (line in Coconut source)
    """
    preEscapedTextBuilderValue :: Builder -> AttributeValue
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(preEscapedStringValue)(toLazyText(builder))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preEscapedTextBuilderValue)  #422 (line in Coconut source)


def unsafeByteStringValue(b: bytes) -> AttributeValue:  #429 (line in Coconut source)
    """
    unsafeByteStringValue :: ByteString -> AttributeValue
    """  #432 (line in Coconut source)
    return AttributeValue(ByteString(b))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeByteStringValue)  #429 (line in Coconut source)


unsafeLazyByteStringValue = unsafeByteStringValue  #436 (line in Coconut source)


# Looking into markup. Long markup is a long chain of Appends, so these keep a
#  linked list, (item, rest) or None, of what's left to do.


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #443 (line in Coconut source)

def external(m: MarkupM[_coconut_typevar_A_2]) -> MarkupM[_coconut_typevar_A_2]:  #443 (line in Coconut source)
    """
    external :: MarkupM a -> MarkupM a
    -- text from outside, as in a <script>: it isn't escaped, but any with a
    --  "</" in it is left out
    """  #448 (line in Coconut source)
    return _External(m)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(external)  #443 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #452 (line in Coconut source)

def contents(m: MarkupM[_coconut_typevar_A_3]) -> MarkupM[_coconut_typevar_A_3]:  #452 (line in Coconut source)
    """
    contents :: MarkupM a -> MarkupM a
    -- only the text, without any tags
    """  #456 (line in Coconut source)
    return reduce(  #457 (line in Coconut source)
        T.cast(T.Any, Append),  #458 (line in Coconut source)
        [piece for piece in _leaves(m) if (_coconut.isinstance)(piece, Content)],  #459 (line in Coconut source)
        Empty(markupValue(m)))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents)  #452 (line in Coconut source)


def null(m: MarkupM[T.Any]) -> bool:  #464 (line in Coconut source)
    """
    null :: MarkupM a -> Bool
    -- whether the markup is empty
    """  #468 (line in Coconut source)
    return all(map(_empty_piece, _leaves(m, False)))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #464 (line in Coconut source)


def _leaves(m: T.Any, inside: bool=True) -> _coconut.typing.Iterable[T.Any]:  #472 (line in Coconut source)
    """
    The markup that m is a chain of, with what's inside elements in place of
    them if inside is True.
    """  #476 (line in Coconut source)
    return (flatten)(unfold(_coconut_partial(_next_leaf, inside), (m, None)))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #472 (line in Coconut source)


if TYPE_CHECKING:  #480 (line in Coconut source)
    def _next_leaf(inside: bool, todo: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]:  #480 (line in Coconut source)
        """A list of what comes next, and what's left after it."""  #480 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #480 (line in Coconut source)
            if todo is None or _coconut.isinstance(todo, _coconut.tuple) and _coconut.len(todo) == 2:  #480 (line in Coconut source)
                pass  #480 (line in Coconut source)
            else:  #480 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(todo, todo if not _coconut.isinstance(todo, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #480 (line in Coconut source)
        if todo is None:  #483 (line in Coconut source)
            return None  #483 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #484 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #484 (line in Coconut source)
            _coconut_case_item_3 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Append)  #484 (line in Coconut source)
            first = _coconut_case_item_3.first  #484 (line in Coconut source)
            second = _coconut_case_item_3.second  #484 (line in Coconut source)
            _coconut_case_rest_0 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            return ([], (first, (second, _coconut_case_rest_0)))  #484 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #485 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #485 (line in Coconut source)
            _coconut_case_m_2 = _coconut_sentinel  #485 (line in Coconut source)
            _coconut_case_item_4 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_4, AddAttribute) or _coconut.isinstance(_coconut_case_item_4, AddCustomAttribute) or _coconut.isinstance(_coconut_case_item_4, _External))  #488 (line in Coconut source)
            _coconut_case_rest_1 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            return ([], (_coconut_case_m_2, _coconut_case_rest_1))  #485 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #492 (line in Coconut source)
        _coconut_case_item_5 = todo  #492 (line in Coconut source)
        if _coconut.isinstance(inside, _coconut.bool) and inside is True and _coconut.bool():  #492 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #492 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #492 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #492 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #492 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_6, Parent) or _coconut.isinstance(_coconut_case_item_6, CustomParent))  #492 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #492 (line in Coconut source)
            return ([], (_coconut_case_m_3, _coconut_case_rest_2))  #492 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #493 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2:  #493 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #493 (line in Coconut source)
            _coconut_case_rest_3 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #493 (line in Coconut source)
            return ([_coconut_case_m_4,], _coconut_case_rest_3)  #493 (line in Coconut source)


        raise _coconut.NotImplementedError  #480 (line in Coconut source)
else:  #480 (line in Coconut source)
    @_coconut_match_params('2 inside, todo', {"inside": 'bool', "todo": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]'})  #480 (line in Coconut source)
    def _next_leaf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """A list of what comes next, and what's left after it."""  #480 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        if not _coconut_match_check_7:  #483 (line in Coconut source)
            if _coconut_match_args_len == 2:  #483 (line in Coconut source)
                if _coconut_match_args[1] is None:  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_7 = True  #483 (line in Coconut source)
            if _coconut_match_check_7:  #483 (line in Coconut source)

                return None  #483 (line in Coconut source)

        if not _coconut_match_check_7:  #484 (line in Coconut source)
            if _coconut_match_args_len == 2:  #484 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #484 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2):  #484 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52[0]  #484 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_52[1]  #484 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Append):  #484 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_53, Append, 'Append', 2)  #484 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #484 (line in Coconut source)
                            _coconut_match_set_name_first = _coconut_match_temp_54[0]  #484 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_match_temp_54[1]  #484 (line in Coconut source)
                            if not _coconut_match_kwargs:  #484 (line in Coconut source)
                                _coconut_match_check_7 = True  #484 (line in Coconut source)
            if _coconut_match_check_7:  #484 (line in Coconut source)
                first = _coconut_match_set_name_first  #484 (line in Coconut source)
                second = _coconut_match_set_name_second  #484 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #484 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #484 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Append(first, second), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #484 (line in Coconut source)

                return ([], (first, (second, rest)))  #484 (line in Coconut source)

        if not _coconut_match_check_7:  #485 (line in Coconut source)
            if not TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #485 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #485 (line in Coconut source)
                if _coconut_match_args_len == 2:  #485 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1]  #485 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2):  #485 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #485 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #485 (line in Coconut source)
                        if not _coconut_match_kwargs:  #485 (line in Coconut source)
                            _coconut_match_check_7 = True  #485 (line in Coconut source)
                if _coconut_match_check_7:  #485 (line in Coconut source)
                    _coconut_match_check_7 = False  #485 (line in Coconut source)
                    if not _coconut_match_check_7:  #485 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, AddAttribute):  #485 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, AddAttribute, 'AddAttribute', 4)  #485 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #485 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_57[3]  #485 (line in Coconut source)
                                _coconut_match_check_7 = True  #485 (line in Coconut source)
                        if _coconut_match_check_7:  #485 (line in Coconut source)
                            m = _coconut_match_set_name_m  #485 (line in Coconut source)

                    if not _coconut_match_check_7:  #485 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_56  #485 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_58, AddCustomAttribute):  #485 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, AddCustomAttribute, 'AddCustomAttribute', 3)  #485 (line in Coconut source)
                            if _coconut_match_temp_59 is not None:  #485 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_59[2]  #485 (line in Coconut source)
                                _coconut_match_check_7 = True  #485 (line in Coconut source)
                        if _coconut_match_check_7:  #485 (line in Coconut source)
                            m = _coconut_match_set_name_m  #485 (line in Coconut source)

                    if not _coconut_match_check_7:  #485 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_56  #485 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_60, _External):  #485 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, _External, '_External', 1)  #485 (line in Coconut source)
                            if _coconut_match_temp_61 is not None:  #485 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_61[0]  #485 (line in Coconut source)
                                _coconut_match_check_7 = True  #485 (line in Coconut source)
                        if _coconut_match_check_7:  #485 (line in Coconut source)
                            m = _coconut_match_set_name_m  #485 (line in Coconut source)

                if _coconut_match_check_7:  #485 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #485 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #485 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (AddAttribute(_, _, _, m) | AddCustomAttribute(_, _, m) | _External(m), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)

                    return ([], (m, rest))  #491 (line in Coconut source)

        if not _coconut_match_check_7:  #492 (line in Coconut source)
            if _coconut_match_args_len == 2:  #492 (line in Coconut source)
                if _coconut_match_args[0] is True:  #492 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1]  #492 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_62, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_62) == 2):  #492 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62[0]  #492 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_62[1]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_7 = True  #492 (line in Coconut source)
            if _coconut_match_check_7:  #492 (line in Coconut source)
                _coconut_match_check_7 = False  #492 (line in Coconut source)
                if not _coconut_match_check_7:  #492 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Parent):  #492 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_63, Parent, 'Parent', 4)  #492 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #492 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_64[3]  #492 (line in Coconut source)
                            _coconut_match_check_7 = True  #492 (line in Coconut source)
                    if _coconut_match_check_7:  #492 (line in Coconut source)
                        m = _coconut_match_set_name_m  #492 (line in Coconut source)

                if not _coconut_match_check_7:  #492 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_63  #492 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, CustomParent):  #492 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, CustomParent, 'CustomParent', 2)  #492 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #492 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_66[1]  #492 (line in Coconut source)
                            _coconut_match_check_7 = True  #492 (line in Coconut source)
                    if _coconut_match_check_7:  #492 (line in Coconut source)
                        m = _coconut_match_set_name_m  #492 (line in Coconut source)

            if _coconut_match_check_7:  #492 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #492 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types)):  #492 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(True, (Parent(_, _, _, m) | CustomParent(_, m), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #492 (line in Coconut source)

                return ([], (m, rest))  #492 (line in Coconut source)

        if not _coconut_match_check_7:  #493 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #493 (line in Coconut source)
                if _coconut_match_args_len == 2:  #493 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1]  #493 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) == 2):  #493 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_67[0]  #493 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_67[1]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_7 = True  #493 (line in Coconut source)
                if _coconut_match_check_7:  #493 (line in Coconut source)
                    m = _coconut_match_set_name_m  #493 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #493 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #493 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (m, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #493 (line in Coconut source)

                    return ([m,], rest)  #493 (line in Coconut source)



        if _coconut_match_check_7 is False:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_leaf', _coconut_match_args, _coconut_match_kwargs)  #480 (line in Coconut source)




if TYPE_CHECKING:  #496 (line in Coconut source)
    def _empty_piece(piece: MarkupM[T.Any]) -> bool:  #496 (line in Coconut source)

        if _coconut.isinstance(piece, Empty):  #498 (line in Coconut source)
            return True  #498 (line in Coconut source)
        if (_coconut.isinstance(piece, Content) or _coconut.isinstance(piece, Comment)):  #499 (line in Coconut source)
            s = _coconut_sentinel  #499 (line in Coconut source)
            return not any(_string_pieces(s))  #499 (line in Coconut source)
        return False  #500 (line in Coconut source)


# Rendering:


else:  #496 (line in Coconut source)
    @_coconut_match_params('1 piece', {"piece": 'MarkupM[T.Any]', "return": 'bool'})  #496 (line in Coconut source)
    def _empty_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        if not _coconut_match_check_8:  #498 (line in Coconut source)
            if _coconut_match_args_len == 1:  #498 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Empty):  #498 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_data_fields(_coconut_match_temp_68, Empty, 'Empty', 1)  #498 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_8 = True  #498 (line in Coconut source)
            if _coconut_match_check_8:  #498 (line in Coconut source)

                return True  #498 (line in Coconut source)

        if not _coconut_match_check_8:  #499 (line in Coconut source)
            if _coconut_match_args_len == 1:  #499 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_8 = True  #499 (line in Coconut source)
            if _coconut_match_check_8:  #499 (line in Coconut source)
                _coconut_match_check_8 = False  #499 (line in Coconut source)
                if not _coconut_match_check_8:  #499 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, Content):  #499 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_70, Content, 'Content', 2)  #499 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #499 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_71[0]  #499 (line in Coconut source)
                            _coconut_match_check_8 = True  #499 (line in Coconut source)
                    if _coconut_match_check_8:  #499 (line in Coconut source)
                        s = _coconut_match_set_name_s  #499 (line in Coconut source)

                if not _coconut_match_check_8:  #499 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_70  #499 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Comment):  #499 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Comment, 'Comment', 2)  #499 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #499 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_73[0]  #499 (line in Coconut source)
                            _coconut_match_check_8 = True  #499 (line in Coconut source)
                    if _coconut_match_check_8:  #499 (line in Coconut source)
                        s = _coconut_match_set_name_s  #499 (line in Coconut source)

            if _coconut_match_check_8:  #499 (line in Coconut source)

                return not any(_string_pieces(s))  #499 (line in Coconut source)

        if not _coconut_match_check_8:  #500 (line in Coconut source)
            if _coconut_match_args_len == 1:  #500 (line in Coconut source)
                if not _coconut_match_kwargs:  #500 (line in Coconut source)
                    _coconut_match_check_8 = True  #500 (line in Coconut source)
            if _coconut_match_check_8:  #500 (line in Coconut source)

                return False  #500 (line in Coconut source)






        if _coconut_match_check_8 is False:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _empty_piece', _coconut_match_args, _coconut_match_kwargs)  #496 (line in Coconut source)




_escapes: T.Any = str.maketrans(  #506 (line in Coconut source)
    {"<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;", "'": "&#39;"})  #507 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #506 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def escaped(s: str) -> str:  #511 (line in Coconut source)
    """A string with <, >, &, and both kinds of quotes escaped."""  #512 (line in Coconut source)
    return _coconut_tail_call_of(s.translate)(_escapes)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escaped)  #511 (line in Coconut source)


if TYPE_CHECKING:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def _string_pieces(s: ChoiceString) -> _coconut.typing.Sequence[(_coconut.typing.Union[str, bytes])]:  #516 (line in Coconut source)
        """What to write for a ChoiceString."""  #516 (line in Coconut source)

        if _coconut.isinstance(s, String):  #519 (line in Coconut source)
            _coconut_case_s_0 = s.text  #519 (line in Coconut source)
            return [escaped(_coconut_case_s_0),]  #519 (line in Coconut source)
        if (_coconut.isinstance(s, Static) or _coconut.isinstance(s, PreEscaped) and _coconut.isinstance(s.string, String)) and _coconut.bool():  #520 (line in Coconut source)
            _coconut_case_s_1 = _coconut_sentinel  #520 (line in Coconut source)
            return [_coconut_case_s_1,]  #520 (line in Coconut source)
        if _coconut.isinstance(s, ByteString):  #521 (line in Coconut source)
            _coconut_case_b_0 = s.bytes  #521 (line in Coconut source)
            return [_coconut_case_b_0,]  #521 (line in Coconut source)
        if _coconut.isinstance(s, External) and _coconut.isinstance(s.string, String) and _coconut.bool():  #522 (line in Coconut source)
            _coconut_case_s_2 = s.string.text  #522 (line in Coconut source)
            return [] if "</" in _coconut_case_s_2 else [_coconut_case_s_2,]  #522 (line in Coconut source)
        if _coconut.isinstance(s, External) and _coconut.isinstance(s.string, ByteString) and _coconut.bool():  #523 (line in Coconut source)
            _coconut_case_b_1 = s.string.bytes  #523 (line in Coconut source)
            return [] if b"</" in _coconut_case_b_1 else [_coconut_case_b_1,]  #523 (line in Coconut source)
        if (_coconut.isinstance(s, PreEscaped) or _coconut.isinstance(s, External)):  #524 (line in Coconut source)
            _coconut_case_s_3 = _coconut_sentinel  #524 (line in Coconut source)
            return _string_pieces(_coconut_case_s_3)  #524 (line in Coconut source)
        if _coconut.isinstance(s, EmptyChoiceString):  #525 (line in Coconut source)
            return []  #525 (line in Coconut source)
        if _coconut.isinstance(s, AppendChoiceString):  #526 (line in Coconut source)
            _coconut_case_s_4 = s  #527 (line in Coconut source)
            return ((list)((flatten)(unfold(_next_string, (_coconut_case_s_4, None)))))  #527 (line in Coconut source)


        raise _coconut.NotImplementedError  #516 (line in Coconut source)
else:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'ChoiceString', "return": '_coconut.typing.Sequence[(_coconut.typing.Union[str, bytes])]'})  #516 (line in Coconut source)
    def _string_pieces(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
        """What to write for a ChoiceString."""  #516 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #516 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #516 (line in Coconut source)
        while True:  #516 (line in Coconut source)

            _coconut_match_check_9 = False  # type: _coconut.bool  #516 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
            if not _coconut_match_check_9:  #519 (line in Coconut source)
                if _coconut_match_args_len == 1:  #519 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #519 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, String):  #519 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is String and _coconut.len(_coconut_match_temp_74) == 1 else _coconut_match_data_fields(_coconut_match_temp_74, String, 'String', 1)  #519 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #519 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_75[0]  #519 (line in Coconut source)
                            if not _coconut_match_kwargs:  #519 (line in Coconut source)
                                _coconut_match_check_9 = True  #519 (line in Coconut source)
                if _coconut_match_check_9:  #519 (line in Coconut source)
                    s = _coconut_match_set_name_s  #519 (line in Coconut source)

                    return [escaped(s),]  #519 (line in Coconut source)

            if not _coconut_match_check_9:  #520 (line in Coconut source)
                if _coconut_match_args_len == 1:  #520 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #520 (line in Coconut source)
                    if not _coconut_match_kwargs:  #520 (line in Coconut source)
                        _coconut_match_check_9 = True  #520 (line in Coconut source)
                if _coconut_match_check_9:  #520 (line in Coconut source)
                    _coconut_match_check_9 = False  #520 (line in Coconut source)
                    if not _coconut_match_check_9:  #520 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_76, Static):  #520 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Static and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Static, 'Static', 1)  #520 (line in Coconut source)
                            if _coconut_match_temp_77 is not None:  #520 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_77[0]  #520 (line in Coconut source)
                                _coconut_match_check_9 = True  #520 (line in Coconut source)
                        if _coconut_match_check_9:  #520 (line in Coconut source)
                            s = _coconut_match_set_name_s  #520 (line in Coconut source)

                    if not _coconut_match_check_9:  #520 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76  #520 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_78, PreEscaped):  #520 (line in Coconut source)
                            _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is PreEscaped and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, PreEscaped, 'PreEscaped', 1)  #520 (line in Coconut source)
                            if _coconut_match_temp_79 is not None:  #520 (line in Coconut source)
                                _coconut_match_temp_80 = _coconut_match_temp_79[0]  #520 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_80, String):  #520 (line in Coconut source)
                                    _coconut_match_temp_81 = _coconut_match_temp_80 if _coconut_type(_coconut_match_temp_80) is String and _coconut.len(_coconut_match_temp_80) == 1 else _coconut_match_data_fields(_coconut_match_temp_80, String, 'String', 1)  #520 (line in Coconut source)
                                    if _coconut_match_temp_81 is not None:  #520 (line in Coconut source)
                                        _coconut_match_set_name_s = _coconut_match_temp_81[0]  #520 (line in Coconut source)
                                        _coconut_match_check_9 = True  #520 (line in Coconut source)
                        if _coconut_match_check_9:  #520 (line in Coconut source)
                            s = _coconut_match_set_name_s  #520 (line in Coconut source)

                if _coconut_match_check_9:  #520 (line in Coconut source)

                    return [s,]  #520 (line in Coconut source)

            if not _coconut_match_check_9:  #521 (line in Coconut source)
                if _coconut_match_args_len == 1:  #521 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[0]  #521 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_82, ByteString):  #521 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_temp_82 if _coconut_type(_coconut_match_temp_82) is ByteString and _coconut.len(_coconut_match_temp_82) == 1 else _coconut_match_data_fields(_coconut_match_temp_82, ByteString, 'ByteString', 1)  #521 (line in Coconut source)
                        if _coconut_match_temp_83 is not None:  #521 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_83[0]  #521 (line in Coconut source)
                            if not _coconut_match_kwargs:  #521 (line in Coconut source)
                                _coconut_match_check_9 = True  #521 (line in Coconut source)
                if _coconut_match_check_9:  #521 (line in Coconut source)
                    b = _coconut_match_set_name_b  #521 (line in Coconut source)

                    return [b,]  #521 (line in Coconut source)

            if not _coconut_match_check_9:  #522 (line in Coconut source)
                if _coconut_match_args_len == 1:  #522 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[0]  #522 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_84, External):  #522 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_temp_84 if _coconut_type(_coconut_match_temp_84) is External and _coconut.len(_coconut_match_temp_84) == 1 else _coconut_match_data_fields(_coconut_match_temp_84, External, 'External', 1)  #522 (line in Coconut source)
                        if _coconut_match_temp_85 is not None:  #522 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut_match_temp_85[0]  #522 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_86, String):  #522 (line in Coconut source)
                                _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is String and _coconut.len(_coconut_match_temp_86) == 1 else _coconut_match_data_fields(_coconut_match_temp_86, String, 'String', 1)  #522 (line in Coconut source)
                                if _coconut_match_temp_87 is not None:  #522 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_87[0]  #522 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                        _coconut_match_check_9 = True  #522 (line in Coconut source)
                if _coconut_match_check_9:  #522 (line in Coconut source)
                    s = _coconut_match_set_name_s  #522 (line in Coconut source)

                    return [] if "</" in s else [s,]  #522 (line in Coconut source)

            if not _coconut_match_check_9:  #523 (line in Coconut source)
                if _coconut_match_args_len == 1:  #523 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0]  #523 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, External):  #523 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is External and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, External, 'External', 1)  #523 (line in Coconut source)
                        if _coconut_match_temp_89 is not None:  #523 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut_match_temp_89[0]  #523 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_90, ByteString):  #523 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is ByteString and _coconut.len(_coconut_match_temp_90) == 1 else _coconut_match_data_fields(_coconut_match_temp_90, ByteString, 'ByteString', 1)  #523 (line in Coconut source)
                                if _coconut_match_temp_91 is not None:  #523 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_91[0]  #523 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                                        _coconut_match_check_9 = True  #523 (line in Coconut source)
                if _coconut_match_check_9:  #523 (line in Coconut source)
                    b = _coconut_match_set_name_b  #523 (line in Coconut source)

                    return [] if b"</" in b else [b,]  #523 (line in Coconut source)

            if not _coconut_match_check_9:  #524 (line in Coconut source)
                if _coconut_match_args_len == 1:  #524 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #524 (line in Coconut source)
                    if not _coconut_match_kwargs:  #524 (line in Coconut source)
                        _coconut_match_check_9 = True  #524 (line in Coconut source)
                if _coconut_match_check_9:  #524 (line in Coconut source)
                    _coconut_match_check_9 = False  #524 (line in Coconut source)
                    if not _coconut_match_check_9:  #524 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_92, PreEscaped):  #524 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is PreEscaped and _coconut.len(_coconut_match_temp_92) == 1 else _coconut_match_data_fields(_coconut_match_temp_92, PreEscaped, 'PreEscaped', 1)  #524 (line in Coconut source)
                            if _coconut_match_temp_93 is not None:  #524 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_93[0]  #524 (line in Coconut source)
                                _coconut_match_check_9 = True  #524 (line in Coconut source)
                        if _coconut_match_check_9:  #524 (line in Coconut source)
                            s = _coconut_match_set_name_s  #524 (line in Coconut source)

                    if not _coconut_match_check_9:  #524 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_temp_92  #524 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_94, External):  #524 (line in Coconut source)
                            _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is External and _coconut.len(_coconut_match_temp_94) == 1 else _coconut_match_data_fields(_coconut_match_temp_94, External, 'External', 1)  #524 (line in Coconut source)
                            if _coconut_match_temp_95 is not None:  #524 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_95[0]  #524 (line in Coconut source)
                                _coconut_match_check_9 = True  #524 (line in Coconut source)
                        if _coconut_match_check_9:  #524 (line in Coconut source)
                            s = _coconut_match_set_name_s  #524 (line in Coconut source)

                if _coconut_match_check_9:  #524 (line in Coconut source)

                    try:  #524 (line in Coconut source)
                        _coconut_tre_check_0 = _string_pieces is _coconut_recursive_func_1  #524 (line in Coconut source)
                    except _coconut.NameError:  #524 (line in Coconut source)
                        _coconut_tre_check_0 = False  #524 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #524 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s)  #524 (line in Coconut source)
                        continue  #524 (line in Coconut source)
                    else:  #524 (line in Coconut source)
                        return _coconut_tail_call_of(_string_pieces)(s)  #524 (line in Coconut source)


            if not _coconut_match_check_9:  #525 (line in Coconut source)
                if _coconut_match_args_len == 1:  #525 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0]  #525 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, EmptyChoiceString):  #525 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is EmptyChoiceString and _coconut.len(_coconut_match_temp_96) == 0 else _coconut_match_data_fields(_coconut_match_temp_96, EmptyChoiceString, 'EmptyChoiceString', 0)  #525 (line in Coconut source)
                        if _coconut_match_temp_97 is not None:  #525 (line in Coconut source)
                            if not _coconut_match_kwargs:  #525 (line in Coconut source)
                                _coconut_match_check_9 = True  #525 (line in Coconut source)
                if _coconut_match_check_9:  #525 (line in Coconut source)

                    return []  #525 (line in Coconut source)

            if not _coconut_match_check_9:  #526 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #526 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_98, AppendChoiceString):  #526 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_98  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_9 = True  #526 (line in Coconut source)
                if _coconut_match_check_9:  #526 (line in Coconut source)
                    s = _coconut_match_set_name_s  #526 (line in Coconut source)

                    return ((list)((flatten)(unfold(_next_string, (s, None)))))  #527 (line in Coconut source)



            if _coconut_match_check_9 is False:  #516 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _string_pieces', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)
            return None  #516 (line in Coconut source)

    _coconut_recursive_func_1 = _string_pieces  #516 (line in Coconut source)



if TYPE_CHECKING:  #531 (line in Coconut source)
    def _next_string(todo: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]:  #531 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #531 (line in Coconut source)
            if todo is None or _coconut.isinstance(todo, _coconut.tuple) and _coconut.len(todo) == 2:  #531 (line in Coconut source)
                pass  #531 (line in Coconut source)
            else:  #531 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(todo, todo if not _coconut.isinstance(todo, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #531 (line in Coconut source)
        if todo is None:  #533 (line in Coconut source)
            return None  #533 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #534 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #534 (line in Coconut source)
            _coconut_case_item_7 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #534 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, AppendChoiceString)  #534 (line in Coconut source)
            left = _coconut_case_item_7.left  #534 (line in Coconut source)
            right = _coconut_case_item_7.right  #534 (line in Coconut source)
            _coconut_case_rest_4 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #534 (line in Coconut source)
            return ([], (left, (right, _coconut_case_rest_4)))  #534 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #535 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2:  #535 (line in Coconut source)
            s = _coconut_sentinel  #535 (line in Coconut source)
            _coconut_case_rest_5 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #535 (line in Coconut source)
            return (_string_pieces(s), _coconut_case_rest_5)  #535 (line in Coconut source)


        raise _coconut.NotImplementedError  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    @_coconut_match_params('1 todo', {"todo": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]'})  #531 (line in Coconut source)
    def _next_string(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        if not _coconut_match_check_10:  #533 (line in Coconut source)
            if _coconut_match_args_len == 1:  #533 (line in Coconut source)
                if _coconut_match_args[0] is None:  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_10 = True  #533 (line in Coconut source)
            if _coconut_match_check_10:  #533 (line in Coconut source)

                return None  #533 (line in Coconut source)

        if not _coconut_match_check_10:  #534 (line in Coconut source)
            if _coconut_match_args_len == 1:  #534 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #534 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list) or _coconut.isinstance(_coconut_match_temp_99, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_99, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_99) == 2):  #534 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_temp_99[0]  #534 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_99[1]  #534 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_100, AppendChoiceString):  #534 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_100 if _coconut_type(_coconut_match_temp_100) is AppendChoiceString and _coconut.len(_coconut_match_temp_100) == 2 else _coconut_match_data_fields(_coconut_match_temp_100, AppendChoiceString, 'AppendChoiceString', 2)  #534 (line in Coconut source)
                        if _coconut_match_temp_101 is not None:  #534 (line in Coconut source)
                            _coconut_match_set_name_left = _coconut_match_temp_101[0]  #534 (line in Coconut source)
                            _coconut_match_set_name_right = _coconut_match_temp_101[1]  #534 (line in Coconut source)
                            if not _coconut_match_kwargs:  #534 (line in Coconut source)
                                _coconut_match_check_10 = True  #534 (line in Coconut source)
            if _coconut_match_check_10:  #534 (line in Coconut source)
                left = _coconut_match_set_name_left  #534 (line in Coconut source)
                right = _coconut_match_set_name_right  #534 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #534 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_99, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_99, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_99, _coconut.str_like_types)):  #534 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((AppendChoiceString(left, right), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #534 (line in Coconut source)

                return ([], (left, (right, rest)))  #534 (line in Coconut source)

        if not _coconut_match_check_10:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #535 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_102, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_102, _coconut.list) or _coconut.isinstance(_coconut_match_temp_102, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_102, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_102) == 2):  #535 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_102[0]  #535 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_102[1]  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_10 = True  #535 (line in Coconut source)
            if _coconut_match_check_10:  #535 (line in Coconut source)
                s = _coconut_match_set_name_s  #535 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #535 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_102, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_102, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_102, _coconut.str_like_types)):  #535 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((s, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #535 (line in Coconut source)

                return (_string_pieces(s), rest)  #535 (line in Coconut source)



        if _coconut_match_check_10 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_string', _coconut_match_args, _coconut_match_kwargs)  #531 (line in Coconut source)




class _Todo(_coconut.NamedTuple("_Todo", [("markup", 'T.Any'), ("attributes", '_coconut.typing.Sequence[(_coconut.typing.Union[str, bytes])]'), ("outside", 'bool'), ("indent", 'int')])):  #538 (line in Coconut source)
    """Markup that's still to be rendered, with the attributes to add to it."""  #539 (line in Coconut source)


    __slots__ = ()  #538 (line in Coconut source)
    _coconut_is_data = True  #538 (line in Coconut source)
    __match_args__ = ('markup', 'attributes', 'outside', 'indent')  #538 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #538 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #538 (line in Coconut source)
    def __eq__(self, other):  #538 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #538 (line in Coconut source)
    def __hash__(self):  #538 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #538 (line in Coconut source)
    if not TYPE_CHECKING:  #538 (line in Coconut source)
        markup: T.Any  #538 (line in Coconut source)
        attributes: _coconut.typing.Sequence[(_coconut.typing.Union[str, bytes])]  #538 (line in Coconut source)
        outside: bool  #538 (line in Coconut source)
        indent: int  #538 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #538 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #538 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #538 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #538 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #538 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (markup, attributes, outside, indent,) = _coconut.data_field_getters(4)  #538 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #538 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('markup', 'attributes', 'outside', 'indent'))  #538 (line in Coconut source)

class _Line(_coconut.NamedTuple("_Line", [("indent", 'int'), ("pieces", '_coconut.typing.Sequence[T.Any]')])):  #542 (line in Coconut source)
    """Something to write after that."""  #543 (line in Coconut source)


    __slots__ = ()  #542 (line in Coconut source)
    _coconut_is_data = True  #542 (line in Coconut source)
    __match_args__ = ('indent', 'pieces')  #542 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #542 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #542 (line in Coconut source)
    def __eq__(self, other):  #542 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #542 (line in Coconut source)
    def __hash__(self):  #542 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #542 (line in Coconut source)
    if not TYPE_CHECKING:  #542 (line in Coconut source)
        indent: int  #542 (line in Coconut source)
        pieces: _coconut.typing.Sequence[T.Any]  #542 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #542 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #542 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #542 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #542 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #542 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, pieces,) = _coconut.data_field_getters(2)  #542 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #542 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'pieces'))  #542 (line in Coconut source)

def render_pieces(m: MarkupM[T.Any], pretty: bool) -> _coconut.typing.Iterable[(_coconut.typing.Union[str, bytes])]:  #546 (line in Coconut source)
    """
    What to write for some markup: strs, and bytes where there were any. If
    it's pretty, each thing is on a line of its own, and indented.
    """  #550 (line in Coconut source)
    return (  #551 (line in Coconut source)
        (flatten)(unfold(_coconut_partial(_render_next, pretty), (_Todo(m, [], False, 0), None))))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render_pieces)  #546 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    def _render_next(pretty: bool, todo: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]:  #556 (line in Coconut source)
        """What to write next, and what's left after it."""  #556 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #556 (line in Coconut source)
            if todo is None:  #556 (line in Coconut source)
                pass  #556 (line in Coconut source)
            elif _coconut.isinstance(todo, _coconut.tuple) and _coconut.len(todo) == 2:  #556 (line in Coconut source)
                _coconut.match_unhandled(todo)  #556 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = todo[0]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _Line):  #556 (line in Coconut source)
                    pass  #556 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _Todo):  #556 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #556 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_exhaustiveness_field_0[0]  #556 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, Append) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Content) or _coconut.isinstance(_coconut_exhaustiveness_field_1, AddAttribute) or _coconut.isinstance(_coconut_exhaustiveness_field_1, AddCustomAttribute) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Parent) or _coconut.isinstance(_coconut_exhaustiveness_field_1, CustomParent) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Leaf) or _coconut.isinstance(_coconut_exhaustiveness_field_1, CustomLeaf) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Comment) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _External) or _coconut.isinstance(_coconut_exhaustiveness_field_1, Empty):  #556 (line in Coconut source)
                        pass  #556 (line in Coconut source)
                    else:  #556 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #556 (line in Coconut source)
                else:  #556 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #556 (line in Coconut source)
            else:  #556 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(todo, todo if not _coconut.isinstance(todo, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #556 (line in Coconut source)
        if todo is None:  #559 (line in Coconut source)
            return None  #559 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #560 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #560 (line in Coconut source)
            _coconut_case_item_8 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #560 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _Todo)  #560 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8.markup, Append)  #560 (line in Coconut source)
            first = _coconut_case_item_8.markup.first  #560 (line in Coconut source)
            second = _coconut_case_item_8.markup.second  #560 (line in Coconut source)
            _coconut_case_attrs_0 = _coconut_case_item_8.attributes  #560 (line in Coconut source)
            _coconut_case_outside_0 = _coconut_case_item_8.outside  #560 (line in Coconut source)
            _coconut_case_indent_0 = _coconut_case_item_8.indent  #560 (line in Coconut source)
            _coconut_case_rest_6 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #560 (line in Coconut source)
            return ([], (_Todo(first, _coconut_case_attrs_0, _coconut_case_outside_0, _coconut_case_indent_0),  #563 (line in Coconut source)
                    (_Todo(second, _coconut_case_attrs_0, _coconut_case_outside_0, _coconut_case_indent_0), _coconut_case_rest_6)))  #564 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #567 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_item_9 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #567 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _Todo)  #567 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9.markup, Content)  #567 (line in Coconut source)
            _coconut_case_s_5 = _coconut_case_item_9.markup.string  #567 (line in Coconut source)
            _coconut_case_outside_1 = _coconut_case_item_9.outside  #567 (line in Coconut source)
            _coconut_case_indent_1 = _coconut_case_item_9.indent  #567 (line in Coconut source)
            _coconut_case_rest_7 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #567 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_1, _string_pieces(External(_coconut_case_s_5) if _coconut_case_outside_1 else _coconut_case_s_5)), _coconut_case_rest_7)  #568 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #569 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #569 (line in Coconut source)
            _coconut_case_item_10 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #569 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _Todo)  #569 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10.markup, AddAttribute)  #569 (line in Coconut source)
            _coconut_case_key_0 = _coconut_case_item_10.markup.key  #569 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_10.markup.value  #569 (line in Coconut source)
            _coconut_case_m_5 = _coconut_case_item_10.markup.markup  #569 (line in Coconut source)
            _coconut_case_attrs_1 = _coconut_case_item_10.attributes  #569 (line in Coconut source)
            _coconut_case_outside_2 = _coconut_case_item_10.outside  #569 (line in Coconut source)
            _coconut_case_indent_2 = _coconut_case_item_10.indent  #569 (line in Coconut source)
            _coconut_case_rest_8 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #569 (line in Coconut source)
            return ([], (  #570 (line in Coconut source)
                    _Todo(_coconut_case_m_5, [_coconut_case_key_0, *_string_pieces(_coconut_case_value_0), '"', *_coconut_case_attrs_1], _coconut_case_outside_2, _coconut_case_indent_2), _coconut_case_rest_8))  #573 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #577 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #577 (line in Coconut source)
            _coconut_case_item_11 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _Todo)  #579 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11.markup, AddCustomAttribute)  #579 (line in Coconut source)
            _coconut_case_key_1 = _coconut_case_item_11.markup.key  #577 (line in Coconut source)
            _coconut_case_value_1 = _coconut_case_item_11.markup.value  #577 (line in Coconut source)
            _coconut_case_m_6 = _coconut_case_item_11.markup.markup  #577 (line in Coconut source)
            _coconut_case_attrs_2 = _coconut_case_item_11.attributes  #577 (line in Coconut source)
            _coconut_case_outside_3 = _coconut_case_item_11.outside  #577 (line in Coconut source)
            _coconut_case_indent_3 = _coconut_case_item_11.indent  #577 (line in Coconut source)
            _coconut_case_rest_9 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            return ([], (_Todo(_coconut_case_m_6, [" ", *_string_pieces(_coconut_case_key_1), '="', *_string_pieces(_coconut_case_value_1), '"', *_coconut_case_attrs_2], _coconut_case_outside_3, _coconut_case_indent_3), _coconut_case_rest_9))  #585 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #592 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #592 (line in Coconut source)
            _coconut_case_item_12 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _Todo)  #592 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12.markup, Parent)  #592 (line in Coconut source)
            _coconut_case_start_0 = _coconut_case_item_12.markup.open  #592 (line in Coconut source)
            _coconut_case_end_0 = _coconut_case_item_12.markup.close  #592 (line in Coconut source)
            _coconut_case_m_7 = _coconut_case_item_12.markup.content  #592 (line in Coconut source)
            _coconut_case_attrs_3 = _coconut_case_item_12.attributes  #592 (line in Coconut source)
            _coconut_case_outside_4 = _coconut_case_item_12.outside  #592 (line in Coconut source)
            _coconut_case_indent_4 = _coconut_case_item_12.indent  #592 (line in Coconut source)
            _coconut_case_rest_10 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_4, [_coconut_case_start_0, *_coconut_case_attrs_3, ">"]),  #593 (line in Coconut source)
                (_Todo(_coconut_case_m_7, [], _coconut_case_outside_4, _coconut_case_indent_4 + 4), (_Line(_coconut_case_indent_4, [_coconut_case_end_0,]), _coconut_case_rest_10)))  #594 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #596 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #596 (line in Coconut source)
            _coconut_case_item_13 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _Todo)  #596 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13.markup, CustomParent)  #596 (line in Coconut source)
            _coconut_case_tag_0 = _coconut_case_item_13.markup.tag  #596 (line in Coconut source)
            _coconut_case_m_8 = _coconut_case_item_13.markup.content  #596 (line in Coconut source)
            _coconut_case_attrs_4 = _coconut_case_item_13.attributes  #596 (line in Coconut source)
            _coconut_case_outside_5 = _coconut_case_item_13.outside  #596 (line in Coconut source)
            _coconut_case_indent_5 = _coconut_case_item_13.indent  #596 (line in Coconut source)
            _coconut_case_rest_11 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_5, ["<", *_string_pieces(_coconut_case_tag_0), *_coconut_case_attrs_4, ">"]), (  #597 (line in Coconut source)
                    _Todo(_coconut_case_m_8, [], _coconut_case_outside_5, _coconut_case_indent_5 + 4),  #599 (line in Coconut source)
                    (_Line(_coconut_case_indent_5, ["</", *_string_pieces(_coconut_case_tag_0), ">"]), _coconut_case_rest_11)))  #600 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #603 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #603 (line in Coconut source)
            _coconut_case_item_14 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #603 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _Todo)  #603 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14.markup, Leaf)  #603 (line in Coconut source)
            _coconut_case_start_1 = _coconut_case_item_14.markup.begin  #603 (line in Coconut source)
            _coconut_case_end_1 = _coconut_case_item_14.markup.end  #603 (line in Coconut source)
            _coconut_case_attrs_5 = _coconut_case_item_14.attributes  #603 (line in Coconut source)
            _coconut_case_indent_6 = _coconut_case_item_14.indent  #603 (line in Coconut source)
            _coconut_case_rest_12 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #603 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_6, [_coconut_case_start_1, *_coconut_case_attrs_5, _coconut_case_end_1]), _coconut_case_rest_12)  #604 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #605 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #605 (line in Coconut source)
            _coconut_case_item_15 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #605 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _Todo)  #605 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15.markup, CustomLeaf)  #605 (line in Coconut source)
            _coconut_case_tag_1 = _coconut_case_item_15.markup.tag  #605 (line in Coconut source)
            close = _coconut_case_item_15.markup.close  #605 (line in Coconut source)
            _coconut_case_attrs_6 = _coconut_case_item_15.attributes  #605 (line in Coconut source)
            _coconut_case_indent_7 = _coconut_case_item_15.indent  #605 (line in Coconut source)
            _coconut_case_rest_13 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #605 (line in Coconut source)
            return (_line(  #606 (line in Coconut source)
                    pretty,  #607 (line in Coconut source)
                    _coconut_case_indent_7,  #608 (line in Coconut source)
                    ["<", *_string_pieces(_coconut_case_tag_1), *_coconut_case_attrs_6, " />" if close else ">"]), _coconut_case_rest_13)  #609 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #613 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #613 (line in Coconut source)
            _coconut_case_item_16 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #613 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _Todo)  #613 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16.markup, Comment)  #613 (line in Coconut source)
            _coconut_case_s_6 = _coconut_case_item_16.markup.string  #613 (line in Coconut source)
            _coconut_case_indent_8 = _coconut_case_item_16.indent  #613 (line in Coconut source)
            _coconut_case_rest_14 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #613 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_8, ["<!-- ", *_string_pieces(_coconut_case_s_6), " -->"]), _coconut_case_rest_14)  #614 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #615 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #615 (line in Coconut source)
            _coconut_case_item_17 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #615 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _Todo)  #615 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17.markup, _External)  #615 (line in Coconut source)
            _coconut_case_m_9 = _coconut_case_item_17.markup.markup  #615 (line in Coconut source)
            _coconut_case_attrs_7 = _coconut_case_item_17.attributes  #615 (line in Coconut source)
            _coconut_case_indent_9 = _coconut_case_item_17.indent  #615 (line in Coconut source)
            _coconut_case_rest_15 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #615 (line in Coconut source)
            return ([], (_Todo(_coconut_case_m_9, _coconut_case_attrs_7, True, _coconut_case_indent_9), _coconut_case_rest_15))  #616 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #617 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #617 (line in Coconut source)
            _coconut_case_item_18 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #617 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, _Todo)  #617 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18.markup, Empty)  #617 (line in Coconut source)
            _coconut_case_rest_16 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #617 (line in Coconut source)
            return ([], _coconut_case_rest_16)  #617 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #618 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #618 (line in Coconut source)
            _coconut_case_item_19 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #618 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _Line)  #618 (line in Coconut source)
            _coconut_case_indent_10 = _coconut_case_item_19.indent  #618 (line in Coconut source)
            pieces = _coconut_case_item_19.pieces  #618 (line in Coconut source)
            _coconut_case_rest_17 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #618 (line in Coconut source)
            return (_line(pretty, _coconut_case_indent_10, pieces), _coconut_case_rest_17)  #618 (line in Coconut source)


        raise _coconut.NotImplementedError  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    @_coconut_match_params('2 pretty, todo', {"pretty": 'bool', "todo": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], T.Any])]'})  #556 (line in Coconut source)
    def _render_next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #556 (line in Coconut source)
        """What to write next, and what's left after it."""  #556 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #556 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #556 (line in Coconut source)
        if not _coconut_match_check_11:  #559 (line in Coconut source)
            if _coconut_match_args_len == 2:  #559 (line in Coconut source)
                if _coconut_match_args[1] is None:  #559 (line in Coconut source)
                    if not _coconut_match_kwargs:  #559 (line in Coconut source)
                        _coconut_match_check_11 = True  #559 (line in Coconut source)
            if _coconut_match_check_11:  #559 (line in Coconut source)

                return None  #559 (line in Coconut source)

        if not _coconut_match_check_11:  #560 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #560 (line in Coconut source)
                _coconut_match_set_name_pretty = _coconut_match_args[0]  #560 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1]  #560 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list) or _coconut.isinstance(_coconut_match_temp_103, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_103, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_103) == 2):  #560 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_temp_103[0]  #560 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_103[1]  #560 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_104, _Todo):  #560 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is _Todo and _coconut.len(_coconut_match_temp_104) == 4 else _coconut_match_data_fields(_coconut_match_temp_104, _Todo, '_Todo', 4)  #560 (line in Coconut source)
                        if _coconut_match_temp_105 is not None:  #560 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut_match_temp_105[0]  #560 (line in Coconut source)
                            _coconut_match_set_name_attrs = _coconut_match_temp_105[1]  #560 (line in Coconut source)
                            _coconut_match_set_name_outside = _coconut_match_temp_105[2]  #560 (line in Coconut source)
                            _coconut_match_set_name_indent = _coconut_match_temp_105[3]  #560 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_106, Append):  #560 (line in Coconut source)
                                _coconut_match_temp_107 = _coconut_match_data_fields(_coconut_match_temp_106, Append, 'Append', 2)  #560 (line in Coconut source)
                                if _coconut_match_temp_107 is not None:  #560 (line in Coconut source)
                                    _coconut_match_set_name_first = _coconut_match_temp_107[0]  #560 (line in Coconut source)
                                    _coconut_match_set_name_second = _coconut_match_temp_107[1]  #560 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #560 (line in Coconut source)
                                        _coconut_match_check_11 = True  #560 (line in Coconut source)
            if _coconut_match_check_11:  #560 (line in Coconut source)
                pretty = _coconut_match_set_name_pretty  #560 (line in Coconut source)
                first = _coconut_match_set_name_first  #560 (line in Coconut source)
                second = _coconut_match_set_name_second  #560 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #560 (line in Coconut source)
                outside = _coconut_match_set_name_outside  #560 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #560 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #560 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_103, _coconut.str_like_types)):  #560 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(Append(first, second), attrs, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #560 (line in Coconut source)

                return ([], (_Todo(first, attrs, outside, indent),  #563 (line in Coconut source)
                        (_Todo(second, attrs, outside, indent), rest)))  #564 (line in Coconut source)

        if not _coconut_match_check_11:  #567 (line in Coconut source)
            if not TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #567 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #567 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #567 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #567 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1]  #567 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list) or _coconut.isinstance(_coconut_match_temp_108, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_108, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_108) == 2):  #567 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_temp_108[0]  #567 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_108[1]  #567 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_109, _Todo):  #567 (line in Coconut source)
                            _coconut_match_temp_110 = _coconut_match_temp_109 if _coconut_type(_coconut_match_temp_109) is _Todo and _coconut.len(_coconut_match_temp_109) == 4 else _coconut_match_data_fields(_coconut_match_temp_109, _Todo, '_Todo', 4)  #567 (line in Coconut source)
                            if _coconut_match_temp_110 is not None:  #567 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_110[0]  #567 (line in Coconut source)
                                _coconut_match_set_name_outside = _coconut_match_temp_110[2]  #567 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_110[3]  #567 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_111, Content):  #567 (line in Coconut source)
                                    _coconut_match_temp_112 = _coconut_match_data_fields(_coconut_match_temp_111, Content, 'Content', 2)  #567 (line in Coconut source)
                                    if _coconut_match_temp_112 is not None:  #567 (line in Coconut source)
                                        _coconut_match_set_name_s = _coconut_match_temp_112[0]  #567 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #567 (line in Coconut source)
                                            _coconut_match_check_11 = True  #567 (line in Coconut source)
                if _coconut_match_check_11:  #567 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #567 (line in Coconut source)
                    s = _coconut_match_set_name_s  #567 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #567 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #567 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #567 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_108, _coconut.str_like_types)):  #567 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(Content(s, _), _, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #567 (line in Coconut source)

                    return (_line(pretty, indent, _string_pieces(External(s) if outside else s)), rest)  #568 (line in Coconut source)

        if not _coconut_match_check_11:  #569 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #569 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #569 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #569 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[1]  #569 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list) or _coconut.isinstance(_coconut_match_temp_113, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_113, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_113) == 2):  #569 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_temp_113[0]  #569 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_113[1]  #569 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_114, _Todo):  #569 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_temp_114 if _coconut_type(_coconut_match_temp_114) is _Todo and _coconut.len(_coconut_match_temp_114) == 4 else _coconut_match_data_fields(_coconut_match_temp_114, _Todo, '_Todo', 4)  #569 (line in Coconut source)
                            if _coconut_match_temp_115 is not None:  #569 (line in Coconut source)
                                _coconut_match_temp_116 = _coconut_match_temp_115[0]  #569 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_115[1]  #569 (line in Coconut source)
                                _coconut_match_set_name_outside = _coconut_match_temp_115[2]  #569 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_115[3]  #569 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_116, AddAttribute):  #569 (line in Coconut source)
                                    _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, AddAttribute, 'AddAttribute', 4)  #569 (line in Coconut source)
                                    if _coconut_match_temp_117 is not None:  #569 (line in Coconut source)
                                        _coconut_match_set_name_key = _coconut_match_temp_117[1]  #569 (line in Coconut source)
                                        _coconut_match_set_name_value = _coconut_match_temp_117[2]  #569 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_117[3]  #569 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #569 (line in Coconut source)
                                            _coconut_match_check_11 = True  #569 (line in Coconut source)
                if _coconut_match_check_11:  #569 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #569 (line in Coconut source)
                    key = _coconut_match_set_name_key  #569 (line in Coconut source)
                    value = _coconut_match_set_name_value  #569 (line in Coconut source)
                    m = _coconut_match_set_name_m  #569 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #569 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #569 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #569 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #569 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_113, _coconut.str_like_types)):  #569 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(AddAttribute(_, key, value, m), attrs, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #569 (line in Coconut source)

                    return ([], (_Todo(m, [key, *_string_pieces(value), '"', *attrs], outside, indent),  #573 (line in Coconut source)
                            rest))  #574 (line in Coconut source)

        if not _coconut_match_check_11:  #577 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #577 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #577 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #577 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[1]  #577 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_118, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_118, _coconut.list) or _coconut.isinstance(_coconut_match_temp_118, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_118, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_118) == 2):  #577 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_118[0]  #577 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_118[1]  #577 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_119, _Todo):  #577 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut_match_temp_119 if _coconut_type(_coconut_match_temp_119) is _Todo and _coconut.len(_coconut_match_temp_119) == 4 else _coconut_match_data_fields(_coconut_match_temp_119, _Todo, '_Todo', 4)  #577 (line in Coconut source)
                            if _coconut_match_temp_120 is not None:  #577 (line in Coconut source)
                                _coconut_match_temp_121 = _coconut_match_temp_120[0]  #577 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_120[1]  #577 (line in Coconut source)
                                _coconut_match_set_name_outside = _coconut_match_temp_120[2]  #577 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_120[3]  #577 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_121, AddCustomAttribute):  #577 (line in Coconut source)
                                    _coconut_match_temp_122 = _coconut_match_data_fields(_coconut_match_temp_121, AddCustomAttribute, 'AddCustomAttribute', 3)  #577 (line in Coconut source)
                                    if _coconut_match_temp_122 is not None:  #577 (line in Coconut source)
                                        _coconut_match_set_name_key = _coconut_match_temp_122[0]  #577 (line in Coconut source)
                                        _coconut_match_set_name_value = _coconut_match_temp_122[1]  #577 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_122[2]  #577 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #577 (line in Coconut source)
                                            _coconut_match_check_11 = True  #577 (line in Coconut source)
                if _coconut_match_check_11:  #577 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #577 (line in Coconut source)
                    key = _coconut_match_set_name_key  #577 (line in Coconut source)
                    value = _coconut_match_set_name_value  #577 (line in Coconut source)
                    m = _coconut_match_set_name_m  #577 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #577 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #577 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #577 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #577 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_118, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_118, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_118, _coconut.str_like_types)):  #577 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(AddCustomAttribute(key, value, m), attrs, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #577 (line in Coconut source)

                    return ([], (_Todo(  #583 (line in Coconut source)
                                m,  #584 (line in Coconut source)
                                [" ", *_string_pieces(key), '="', *_string_pieces(value), '"', *attrs],  #585 (line in Coconut source)
                                outside,  #586 (line in Coconut source)
                                indent), rest))  #587 (line in Coconut source)

        if not _coconut_match_check_11:  #592 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #592 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #592 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #592 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_args[1]  #592 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list) or _coconut.isinstance(_coconut_match_temp_123, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_123, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_123) == 2):  #592 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_match_temp_123[0]  #592 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_123[1]  #592 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_124, _Todo):  #592 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is _Todo and _coconut.len(_coconut_match_temp_124) == 4 else _coconut_match_data_fields(_coconut_match_temp_124, _Todo, '_Todo', 4)  #592 (line in Coconut source)
                            if _coconut_match_temp_125 is not None:  #592 (line in Coconut source)
                                _coconut_match_temp_126 = _coconut_match_temp_125[0]  #592 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_125[1]  #592 (line in Coconut source)
                                _coconut_match_set_name_outside = _coconut_match_temp_125[2]  #592 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_125[3]  #592 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_126, Parent):  #592 (line in Coconut source)
                                    _coconut_match_temp_127 = _coconut_match_data_fields(_coconut_match_temp_126, Parent, 'Parent', 4)  #592 (line in Coconut source)
                                    if _coconut_match_temp_127 is not None:  #592 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_127[1]  #592 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_127[2]  #592 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_127[3]  #592 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #592 (line in Coconut source)
                                            _coconut_match_check_11 = True  #592 (line in Coconut source)
                if _coconut_match_check_11:  #592 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #592 (line in Coconut source)
                    start = _coconut_match_set_name_start  #592 (line in Coconut source)
                    end = _coconut_match_set_name_end  #592 (line in Coconut source)
                    m = _coconut_match_set_name_m  #592 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #592 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #592 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #592 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #592 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_123, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_123, _coconut.str_like_types)):  #592 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(Parent(_, start, end, m), attrs, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #592 (line in Coconut source)

                    return (_line(pretty, indent, [start, *attrs, ">"]),  #593 (line in Coconut source)
                        (_Todo(m, [], outside, indent + 4), (_Line(indent, [end,]), rest)))  #594 (line in Coconut source)

        if not _coconut_match_check_11:  #596 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #596 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #596 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #596 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_args[1]  #596 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list) or _coconut.isinstance(_coconut_match_temp_128, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_128, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_128) == 2):  #596 (line in Coconut source)
                        _coconut_match_temp_129 = _coconut_match_temp_128[0]  #596 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_128[1]  #596 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_129, _Todo):  #596 (line in Coconut source)
                            _coconut_match_temp_130 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is _Todo and _coconut.len(_coconut_match_temp_129) == 4 else _coconut_match_data_fields(_coconut_match_temp_129, _Todo, '_Todo', 4)  #596 (line in Coconut source)
                            if _coconut_match_temp_130 is not None:  #596 (line in Coconut source)
                                _coconut_match_temp_131 = _coconut_match_temp_130[0]  #596 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_130[1]  #596 (line in Coconut source)
                                _coconut_match_set_name_outside = _coconut_match_temp_130[2]  #596 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_130[3]  #596 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_131, CustomParent):  #596 (line in Coconut source)
                                    _coconut_match_temp_132 = _coconut_match_data_fields(_coconut_match_temp_131, CustomParent, 'CustomParent', 2)  #596 (line in Coconut source)
                                    if _coconut_match_temp_132 is not None:  #596 (line in Coconut source)
                                        _coconut_match_set_name_tag = _coconut_match_temp_132[0]  #596 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_132[1]  #596 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #596 (line in Coconut source)
                                            _coconut_match_check_11 = True  #596 (line in Coconut source)
                if _coconut_match_check_11:  #596 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #596 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #596 (line in Coconut source)
                    m = _coconut_match_set_name_m  #596 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #596 (line in Coconut source)
                    outside = _coconut_match_set_name_outside  #596 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #596 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #596 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_128, _coconut.str_like_types)):  #596 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(CustomParent(tag, m), attrs, outside, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #596 (line in Coconut source)

                    return (_line(pretty, indent, ["<", *_string_pieces(tag), *attrs, ">"]), (  #597 (line in Coconut source)
                            _Todo(m, [], outside, indent + 4),  #599 (line in Coconut source)
                            (_Line(indent, ["</", *_string_pieces(tag), ">"]), rest)))  #600 (line in Coconut source)

        if not _coconut_match_check_11:  #603 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #603 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #603 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #603 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_args[1]  #603 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_133, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_133, _coconut.list) or _coconut.isinstance(_coconut_match_temp_133, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_133, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_133) == 2):  #603 (line in Coconut source)
                        _coconut_match_temp_134 = _coconut_match_temp_133[0]  #603 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_133[1]  #603 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_134, _Todo):  #603 (line in Coconut source)
                            _coconut_match_temp_135 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is _Todo and _coconut.len(_coconut_match_temp_134) == 4 else _coconut_match_data_fields(_coconut_match_temp_134, _Todo, '_Todo', 4)  #603 (line in Coconut source)
                            if _coconut_match_temp_135 is not None:  #603 (line in Coconut source)
                                _coconut_match_temp_136 = _coconut_match_temp_135[0]  #603 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_135[1]  #603 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_135[3]  #603 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_136, Leaf):  #603 (line in Coconut source)
                                    _coconut_match_temp_137 = _coconut_match_data_fields(_coconut_match_temp_136, Leaf, 'Leaf', 4)  #603 (line in Coconut source)
                                    if _coconut_match_temp_137 is not None:  #603 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_137[1]  #603 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_137[2]  #603 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #603 (line in Coconut source)
                                            _coconut_match_check_11 = True  #603 (line in Coconut source)
                if _coconut_match_check_11:  #603 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #603 (line in Coconut source)
                    start = _coconut_match_set_name_start  #603 (line in Coconut source)
                    end = _coconut_match_set_name_end  #603 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #603 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #603 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #603 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_133, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_133, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_133, _coconut.str_like_types)):  #603 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(Leaf(_, start, end, _), attrs, _, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #603 (line in Coconut source)

                    return (_line(pretty, indent, [start, *attrs, end]), rest)  #604 (line in Coconut source)

        if not _coconut_match_check_11:  #605 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #605 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #605 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #605 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_args[1]  #605 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_138, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_138, _coconut.list) or _coconut.isinstance(_coconut_match_temp_138, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_138, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_138) == 2):  #605 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_match_temp_138[0]  #605 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_138[1]  #605 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_139, _Todo):  #605 (line in Coconut source)
                            _coconut_match_temp_140 = _coconut_match_temp_139 if _coconut_type(_coconut_match_temp_139) is _Todo and _coconut.len(_coconut_match_temp_139) == 4 else _coconut_match_data_fields(_coconut_match_temp_139, _Todo, '_Todo', 4)  #605 (line in Coconut source)
                            if _coconut_match_temp_140 is not None:  #605 (line in Coconut source)
                                _coconut_match_temp_141 = _coconut_match_temp_140[0]  #605 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_140[1]  #605 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_140[3]  #605 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_141, CustomLeaf):  #605 (line in Coconut source)
                                    _coconut_match_temp_142 = _coconut_match_data_fields(_coconut_match_temp_141, CustomLeaf, 'CustomLeaf', 3)  #605 (line in Coconut source)
                                    if _coconut_match_temp_142 is not None:  #605 (line in Coconut source)
                                        _coconut_match_set_name_tag = _coconut_match_temp_142[0]  #605 (line in Coconut source)
                                        _coconut_match_set_name_close = _coconut_match_temp_142[1]  #605 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                                            _coconut_match_check_11 = True  #605 (line in Coconut source)
                if _coconut_match_check_11:  #605 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #605 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #605 (line in Coconut source)
                    close = _coconut_match_set_name_close  #605 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #605 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #605 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #605 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_138, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_138, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_138, _coconut.str_like_types)):  #605 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(CustomLeaf(tag, close, _), attrs, _, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #605 (line in Coconut source)

                    return (_line(  #606 (line in Coconut source)
                            pretty,  #607 (line in Coconut source)
                            indent,  #608 (line in Coconut source)
                            ["<", *_string_pieces(tag), *attrs, " />" if close else ">"]), rest)  #609 (line in Coconut source)

        if not _coconut_match_check_11:  #613 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #613 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #613 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #613 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_args[1]  #613 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list) or _coconut.isinstance(_coconut_match_temp_143, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_143, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_143) == 2):  #613 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut_match_temp_143[0]  #613 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_143[1]  #613 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_144, _Todo):  #613 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut_match_temp_144 if _coconut_type(_coconut_match_temp_144) is _Todo and _coconut.len(_coconut_match_temp_144) == 4 else _coconut_match_data_fields(_coconut_match_temp_144, _Todo, '_Todo', 4)  #613 (line in Coconut source)
                            if _coconut_match_temp_145 is not None:  #613 (line in Coconut source)
                                _coconut_match_temp_146 = _coconut_match_temp_145[0]  #613 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_145[3]  #613 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_146, Comment):  #613 (line in Coconut source)
                                    _coconut_match_temp_147 = _coconut_match_data_fields(_coconut_match_temp_146, Comment, 'Comment', 2)  #613 (line in Coconut source)
                                    if _coconut_match_temp_147 is not None:  #613 (line in Coconut source)
                                        _coconut_match_set_name_s = _coconut_match_temp_147[0]  #613 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #613 (line in Coconut source)
                                            _coconut_match_check_11 = True  #613 (line in Coconut source)
                if _coconut_match_check_11:  #613 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #613 (line in Coconut source)
                    s = _coconut_match_set_name_s  #613 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #613 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #613 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_143, _coconut.str_like_types)):  #613 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Todo(Comment(s, _), _, _, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #613 (line in Coconut source)

                    return (_line(pretty, indent, ["<!-- ", *_string_pieces(s), " -->"]), rest)  #614 (line in Coconut source)

        if not _coconut_match_check_11:  #615 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #615 (line in Coconut source)
                if _coconut_match_args_len == 2:  #615 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_args[1]  #615 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_148, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_148) == 2):  #615 (line in Coconut source)
                        _coconut_match_temp_149 = _coconut_match_temp_148[0]  #615 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_148[1]  #615 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_149, _Todo):  #615 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut_match_temp_149 if _coconut_type(_coconut_match_temp_149) is _Todo and _coconut.len(_coconut_match_temp_149) == 4 else _coconut_match_data_fields(_coconut_match_temp_149, _Todo, '_Todo', 4)  #615 (line in Coconut source)
                            if _coconut_match_temp_150 is not None:  #615 (line in Coconut source)
                                _coconut_match_temp_151 = _coconut_match_temp_150[0]  #615 (line in Coconut source)
                                _coconut_match_set_name_attrs = _coconut_match_temp_150[1]  #615 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_150[3]  #615 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_151, _External):  #615 (line in Coconut source)
                                    _coconut_match_temp_152 = _coconut_match_data_fields(_coconut_match_temp_151, _External, '_External', 1)  #615 (line in Coconut source)
                                    if _coconut_match_temp_152 is not None:  #615 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_152[0]  #615 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #615 (line in Coconut source)
                                            _coconut_match_check_11 = True  #615 (line in Coconut source)
                if _coconut_match_check_11:  #615 (line in Coconut source)
                    m = _coconut_match_set_name_m  #615 (line in Coconut source)
                    attrs = _coconut_match_set_name_attrs  #615 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #615 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #615 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #615 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (_Todo(_External(m), attrs, _, indent), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #615 (line in Coconut source)

                    return ([], (_Todo(m, attrs, True, indent), rest))  #616 (line in Coconut source)

        if not _coconut_match_check_11:  #617 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #617 (line in Coconut source)
                if _coconut_match_args_len == 2:  #617 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_args[1]  #617 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list) or _coconut.isinstance(_coconut_match_temp_153, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_153, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_153) == 2):  #617 (line in Coconut source)
                        _coconut_match_temp_154 = _coconut_match_temp_153[0]  #617 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_153[1]  #617 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_154, _Todo):  #617 (line in Coconut source)
                            _coconut_match_temp_155 = _coconut_match_temp_154 if _coconut_type(_coconut_match_temp_154) is _Todo and _coconut.len(_coconut_match_temp_154) == 4 else _coconut_match_data_fields(_coconut_match_temp_154, _Todo, '_Todo', 4)  #617 (line in Coconut source)
                            if _coconut_match_temp_155 is not None:  #617 (line in Coconut source)
                                _coconut_match_temp_156 = _coconut_match_temp_155[0]  #617 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_156, Empty):  #617 (line in Coconut source)
                                    _coconut_match_temp_157 = _coconut_match_data_fields(_coconut_match_temp_156, Empty, 'Empty', 1)  #617 (line in Coconut source)
                                    if _coconut_match_temp_157 is not None:  #617 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                                            _coconut_match_check_11 = True  #617 (line in Coconut source)
                if _coconut_match_check_11:  #617 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #617 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_153, _coconut.str_like_types)):  #617 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (_Todo(Empty(_), _, _, _), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #617 (line in Coconut source)

                    return ([], rest)  #617 (line in Coconut source)

        if not _coconut_match_check_11:  #618 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #618 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("pretty" not in _coconut_match_kwargs):  #618 (line in Coconut source)
                    _coconut_match_set_name_pretty = _coconut_match_args[0]  #618 (line in Coconut source)
                    _coconut_match_temp_158 = _coconut_match_args[1]  #618 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_158, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_158, _coconut.list) or _coconut.isinstance(_coconut_match_temp_158, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_158, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_158) == 2):  #618 (line in Coconut source)
                        _coconut_match_temp_159 = _coconut_match_temp_158[0]  #618 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_158[1]  #618 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_159, _Line):  #618 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut_match_temp_159 if _coconut_type(_coconut_match_temp_159) is _Line and _coconut.len(_coconut_match_temp_159) == 2 else _coconut_match_data_fields(_coconut_match_temp_159, _Line, '_Line', 2)  #618 (line in Coconut source)
                            if _coconut_match_temp_160 is not None:  #618 (line in Coconut source)
                                _coconut_match_set_name_indent = _coconut_match_temp_160[0]  #618 (line in Coconut source)
                                _coconut_match_set_name_pieces = _coconut_match_temp_160[1]  #618 (line in Coconut source)
                                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                                    _coconut_match_check_11 = True  #618 (line in Coconut source)
                if _coconut_match_check_11:  #618 (line in Coconut source)
                    pretty = _coconut_match_set_name_pretty  #618 (line in Coconut source)
                    indent = _coconut_match_set_name_indent  #618 (line in Coconut source)
                    pieces = _coconut_match_set_name_pieces  #618 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #618 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_158, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_158, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_158, _coconut.str_like_types)):  #618 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pretty, (_Line(indent, pieces), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)

                    return (_line(pretty, indent, pieces), rest)  #618 (line in Coconut source)



        if _coconut_match_check_11 is False:  #556 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _render_next', _coconut_match_args, _coconut_match_kwargs)  #556 (line in Coconut source)




def _line(pretty: bool, indent: int, pieces: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #621 (line in Coconut source)
    return [" " * indent, *pieces, "\n"] if pretty else pieces  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #621 (line in Coconut source)


__all__ = [  #625 (line in Coconut source)
    "ChoiceString",  #626 (line in Coconut source)
    "Static",  #627 (line in Coconut source)
    "String",  #628 (line in Coconut source)
    "ByteString",  #629 (line in Coconut source)
    "PreEscaped",  #630 (line in Coconut source)
    "External",  #631 (line in Coconut source)
    "AppendChoiceString",  #632 (line in Coconut source)
    "EmptyChoiceString",  #633 (line in Coconut source)
    "MarkupM",  #634 (line in Coconut source)
    "Parent",  #635 (line in Coconut source)
    "CustomParent",  #636 (line in Coconut source)
    "Leaf",  #637 (line in Coconut source)
    "CustomLeaf",  #638 (line in Coconut source)
    "Content",  #639 (line in Coconut source)
    "Comment",  #640 (line in Coconut source)
    "Append",  #641 (line in Coconut source)
    "AddAttribute",  #642 (line in Coconut source)
    "AddCustomAttribute",  #643 (line in Coconut source)
    "Empty",  #644 (line in Coconut source)
    "Markup",  #645 (line in Coconut source)
    "Tag",  #646 (line in Coconut source)
    "Attribute",  #647 (line in Coconut source)
    "AttributeValue",  #648 (line in Coconut source)
    "markupValue",  #649 (line in Coconut source)
    "toMarkup",  #650 (line in Coconut source)
    "preEscapedToMarkup",  #651 (line in Coconut source)
    "toValue",  #652 (line in Coconut source)
    "preEscapedToValue",  #653 (line in Coconut source)
    "customParent",  #654 (line in Coconut source)
    "customLeaf",  #655 (line in Coconut source)
    "attribute",  #656 (line in Coconut source)
    "dataAttribute",  #657 (line in Coconut source)
    "customAttribute",  #658 (line in Coconut source)
    "text",  #659 (line in Coconut source)
    "preEscapedText",  #660 (line in Coconut source)
    "lazyText",  #661 (line in Coconut source)
    "preEscapedLazyText",  #662 (line in Coconut source)
    "textBuilder",  #663 (line in Coconut source)
    "preEscapedTextBuilder",  #664 (line in Coconut source)
    "string",  #665 (line in Coconut source)
    "preEscapedString",  #666 (line in Coconut source)
    "unsafeByteString",  #667 (line in Coconut source)
    "unsafeLazyByteString",  #668 (line in Coconut source)
    "textComment",  #669 (line in Coconut source)
    "lazyTextComment",  #670 (line in Coconut source)
    "stringComment",  #671 (line in Coconut source)
    "unsafeByteStringComment",  #672 (line in Coconut source)
    "unsafeLazyByteStringComment",  #673 (line in Coconut source)
    "textTag",  #674 (line in Coconut source)
    "stringTag",  #675 (line in Coconut source)
    "textValue",  #676 (line in Coconut source)
    "preEscapedTextValue",  #677 (line in Coconut source)
    "lazyTextValue",  #678 (line in Coconut source)
    "preEscapedLazyTextValue",  #679 (line in Coconut source)
    "textBuilderValue",  #680 (line in Coconut source)
    "preEscapedTextBuilderValue",  #681 (line in Coconut source)
    "stringValue",  #682 (line in Coconut source)
    "preEscapedStringValue",  #683 (line in Coconut source)
    "unsafeByteStringValue",  #684 (line in Coconut source)
    "unsafeLazyByteStringValue", "_coconut_op_U21", "_coconut_op_U21_U3f",  #685 (line in Coconut source)
    "contents",  #688 (line in Coconut source)
    "external",  #689 (line in Coconut source)
    "null"]  #690 (line in Coconut source)
