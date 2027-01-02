#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xafdab82b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Language/Haskell/Extension.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Extension: Haskell's dialects and extensions, by their names.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.Data.Char import isAlphaNum  #5 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #6 (line in Coconut source)
from prelude.Distribution.Parsec import munch1  #6 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #7 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)


@deriving(Ord, Read)  #12 (line in Coconut source)
class Language(_coconut.NamedTuple("Language", [("name", 'str')])):  #13 (line in Coconut source)
    """
    data Language = Haskell98 | Haskell2010 | GHC2021 | GHC2024
        | UnknownLanguage String
        deriving (Eq, Ord, Show, Read)
    -- each by its name
    """  #19 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('name',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        name: str  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @_coconut_tco  #21 (line in Coconut source)
    def __pretty__(self) -> Doc:  #21 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.name)  #21 (line in Coconut source)


    @staticmethod  #23 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def __parsec__() -> ParsecParser[Language]:  #24 (line in Coconut source)
        return _coconut_tail_call_of(munch1(isAlphaNum).__fmap__)(Language)  #24 (line in Coconut source)


    #: knownLanguages :: [Language]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #24 (line in Coconut source)

knownLanguages: _coconut.typing.Sequence[Language] = [  #28 (line in Coconut source)
    Language("Haskell98"),  #29 (line in Coconut source)
    Language("Haskell2010"),  #30 (line in Coconut source)
    Language("GHC2021"),  #31 (line in Coconut source)
    Language("GHC2024")]  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


@deriving(Ord, Read)  #36 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Extension'))  #37 (line in Coconut source)
class _coconut_union_Extension(_coconut.union_base):  #37 (line in Coconut source)
    """
    data Extension = EnableExtension KnownExtension | DisableExtension KnownExtension
        | UnknownExtension String
        deriving (Eq, Ord, Show, Read)
    -- a KnownExtension is a str, one of knownExtensions
    """  #43 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EnableExtension], _coconut.typing.Type[DisableExtension], _coconut.typing.Type[UnknownExtension]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Extension]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('EnableExtension', 'DisableExtension', 'UnknownExtension')  #37 (line in Coconut source)

    if TYPE_CHECKING:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        def __pretty__(self: Extension) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #50 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #50 (line in Coconut source)
                if _coconut.isinstance(self, DisableExtension) or _coconut.isinstance(self, EnableExtension) or _coconut.isinstance(self, UnknownExtension):  #50 (line in Coconut source)
                    pass  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #50 (line in Coconut source)
            if _coconut.isinstance(self, DisableExtension):  #52 (line in Coconut source)
                _coconut_case_name_0 = self.name  #52 (line in Coconut source)
                return text(f"No{_coconut_case_name_0}")  #52 (line in Coconut source)
            if (_coconut.isinstance(self, EnableExtension) or _coconut.isinstance(self, UnknownExtension)):  #53 (line in Coconut source)
                _coconut_case_name_1 = _coconut_sentinel  #53 (line in Coconut source)
                return text(_coconut_case_name_1)  #53 (line in Coconut source)

            raise _coconut.NotImplementedError  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #50 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            if not _coconut_match_check_0:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, DisableExtension):  #52 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, DisableExtension, 'DisableExtension', 1)  #52 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    name = _coconut_match_set_name_name  #52 (line in Coconut source)

                    return _coconut_tail_call_of(text)(f"No{name}")  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)
                    if not _coconut_match_check_0:  #53 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, EnableExtension):  #53 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, EnableExtension, 'EnableExtension', 1)  #53 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_3[0]  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                        if _coconut_match_check_0:  #53 (line in Coconut source)
                            name = _coconut_match_set_name_name  #53 (line in Coconut source)

                    if not _coconut_match_check_0:  #53 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2  #53 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, UnknownExtension):  #53 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, UnknownExtension, 'UnknownExtension', 1)  #53 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #53 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_5[0]  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                        if _coconut_match_check_0:  #53 (line in Coconut source)
                            name = _coconut_match_set_name_name  #53 (line in Coconut source)

                if _coconut_match_check_0:  #53 (line in Coconut source)

                    return _coconut_tail_call_of(text)(name)  #53 (line in Coconut source)


            if _coconut_match_check_0 is False:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __parsec__() -> ParsecParser[Extension]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(munch1(isAlphaNum).__fmap__)(classifyExtension)  #57 (line in Coconut source)


    #: knownExtensions :: [KnownExtension]

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)
class EnableExtension(_coconut_union_Extension, _coconut.NamedTuple("EnableExtension", [("name", 'str')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('name',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        name: str  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #45 (line in Coconut source)
class DisableExtension(_coconut_union_Extension, _coconut.NamedTuple("DisableExtension", [("name", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('name',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        name: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #46 (line in Coconut source)
class UnknownExtension(_coconut_union_Extension, _coconut.NamedTuple("UnknownExtension", [("name", 'str')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('name',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        name: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #47 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    Extension: _coconut.typing.TypeAlias = EnableExtension | DisableExtension | UnknownExtension  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_Extension.__union_variants__ = (EnableExtension, DisableExtension, UnknownExtension)  #37 (line in Coconut source)
    _coconut_union_Extension.__union__ = _coconut_union_Extension  #37 (line in Coconut source)
    Extension = _coconut_union_Extension  #37 (line in Coconut source)

knownExtensions: _coconut.typing.Sequence[str] = """
OverlappingInstances UndecidableInstances IncoherentInstances DoRec
RecursiveDo ParallelListComp MultiParamTypeClasses MonomorphismRestriction
DeepSubsumption FunctionalDependencies Rank2Types RankNTypes
PolymorphicComponents ExistentialQuantification ScopedTypeVariables
PatternSignatures ImplicitParams FlexibleContexts FlexibleInstances
EmptyDataDecls CPP KindSignatures BangPatterns TypeSynonymInstances
TemplateHaskell ForeignFunctionInterface Arrows Generics ImplicitPrelude
NamedFieldPuns PatternGuards GeneralizedNewtypeDeriving
GeneralisedNewtypeDeriving ExtensibleRecords RestrictedTypeSynonyms
HereDocuments MagicHash TypeFamilies StandaloneDeriving UnicodeSyntax
UnliftedFFITypes InterruptibleFFI CApiFFI LiberalTypeSynonyms TypeOperators
RecordWildCards RecordPuns DisambiguateRecordFields TraditionalRecordSyntax
OverloadedStrings GADTs GADTSyntax MonoPatBinds RelaxedPolyRec
ExtendedDefaultRules NamedDefaults UnboxedTuples DeriveDataTypeable
DeriveGeneric DefaultSignatures InstanceSigs ConstrainedClassMethods
PackageImports ImpredicativeTypes NewQualifiedOperators PostfixOperators
QuasiQuotes TransformListComp MonadComprehensions ViewPatterns XmlSyntax
RegularPatterns TupleSections GHCForeignImportPrim NPlusKPatterns
DoAndIfThenElse MultiWayIf LambdaCase RebindableSyntax ExplicitForAll
DatatypeContexts MonoLocalBinds DeriveFunctor DeriveTraversable
DeriveFoldable NondecreasingIndentation SafeImports Safe Trustworthy Unsafe
ConstraintKinds PolyKinds DataKinds TypeData ParallelArrays RoleAnnotations
OverloadedLists EmptyCase AutoDeriveTypeable NegativeLiterals BinaryLiterals
NumDecimals NullaryTypeClasses ExplicitNamespaces AllowAmbiguousTypes
JavaScriptFFI PatternSynonyms PartialTypeSignatures NamedWildCards
DeriveAnyClass DeriveLift StaticPointers StrictData Strict ApplicativeDo
DuplicateRecordFields TypeApplications TypeInType UndecidableSuperClasses
MonadFailDesugaring TemplateHaskellQuotes OverloadedLabels
TypeFamilyDependencies DerivingStrategies DerivingVia UnboxedSums
HexFloatLiterals BlockArguments NumericUnderscores QuantifiedConstraints
StarIsType EmptyDataDeriving CUSKs ImportQualifiedPost
StandaloneKindSignatures UnliftedNewtypes LexicalNegation QualifiedDo
LinearTypes RequiredTypeArguments FieldSelectors OverloadedRecordDot
OverloadedRecordUpdate UnliftedDatatypes ExtendedLiterals
AlternativeLayoutRule AlternativeLayoutRuleTransitional RelaxedLayout
TypeAbstractions ListTuplePuns MultilineStrings OrPatterns
ExplicitLevelImports ImplicitStagePersistence QualifiedStrings Modifiers
""".split()  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)

_KNOWN = frozenset(knownExtensions)  #101 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    def classifyExtension(name: str) -> Extension:  #104 (line in Coconut source)
        """
    classifyExtension :: String -> Extension
    -- an extension by its name, or what turns it off by the name after a No
    """  #104 (line in Coconut source)


        if name in _KNOWN:  #112 (line in Coconut source)
            return EnableExtension(name)  #112 (line in Coconut source)
        _coconut_case_item_0 = name  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_name_2 = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_case_name_2 in _KNOWN:  #113 (line in Coconut source)
                return DisableExtension(_coconut_case_name_2)  #113 (line in Coconut source)
        return UnknownExtension(name)  #114 (line in Coconut source)


#: deprecatedExtensions :: [(Extension, Maybe Extension)]
#: -- extensions that are called something else now
else:  #104 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": 'Extension'})  #104 (line in Coconut source)
    def classifyExtension(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    classifyExtension :: String -> Extension
    -- an extension by its name, or what turns it off by the name after a No
    """  #104 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #112 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_6  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                name = _coconut_match_set_name_name  #112 (line in Coconut source)
                if name in _KNOWN:  #112 (line in Coconut source)

                    return EnableExtension(name)  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_1 = False  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("No")):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #113 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_7  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                name = _coconut_match_set_name_name  #113 (line in Coconut source)
                if name in _KNOWN:  #113 (line in Coconut source)

                    return DisableExtension(name)  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #114 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_8  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                name = _coconut_match_set_name_name  #114 (line in Coconut source)

                return UnknownExtension(name)  #114 (line in Coconut source)





        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def classifyExtension', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




deprecatedExtensions: _coconut.typing.Sequence[(_coconut.typing.Tuple[Extension, Maybe[Extension]])] = [  #119 (line in Coconut source)
    (EnableExtension("RecordPuns"), Just(EnableExtension("NamedFieldPuns"))),  #120 (line in Coconut source)
    (EnableExtension("PatternSignatures"), Just(EnableExtension("ScopedTypeVariables")))]  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "classifyExtension",  #126 (line in Coconut source)
    "deprecatedExtensions",  #127 (line in Coconut source)
    "DisableExtension",  #128 (line in Coconut source)
    "EnableExtension",  #129 (line in Coconut source)
    "Extension",  #130 (line in Coconut source)
    "knownExtensions",  #131 (line in Coconut source)
    "knownLanguages",  #132 (line in Coconut source)
    "Language",  #133 (line in Coconut source)
    "UnknownExtension"]  #134 (line in Coconut source)
