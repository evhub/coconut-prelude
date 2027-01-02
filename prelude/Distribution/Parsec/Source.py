#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b6f1698

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Parsec/Source.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Parsec.Source: what a warning or an error is about.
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



from prelude.base.deriving import Ord  #5 (line in Coconut source)
from prelude.base.deriving import deriving  #5 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #9 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PSource: 'PSource[_coconut.typing.Any]'  #9 (line in Coconut source)
@deriving(Ord)  #8 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PSource'))  #9 (line in Coconut source)
class _coconut_union_PSource(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #9 (line in Coconut source)
    """
    data PSource src = PKnownSource src | PUnknownSource
        deriving (Eq, Ord, Show, Functor)
    """  #13 (line in Coconut source)

    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PSource[_coconut.typing.Any]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PSource[_coconut.typing.Any]]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('PKnownSource', 'PUnknownSource')  #9 (line in Coconut source)

    if TYPE_CHECKING:  #19 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[PKnownSource[_coconut_typevar_A_0], PUnknownSource[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PSource[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #19 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #19 (line in Coconut source)
                if _coconut.isinstance(self, PKnownSource) or _coconut.isinstance(self, PUnknownSource):  #19 (line in Coconut source)
                    pass  #19 (line in Coconut source)
                else:  #19 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #19 (line in Coconut source)
            if _coconut.isinstance(self, PKnownSource):  #21 (line in Coconut source)
                source = self.source  #21 (line in Coconut source)
                return PKnownSource(func(source))  #21 (line in Coconut source)
            if _coconut.isinstance(self, PUnknownSource):  #22 (line in Coconut source)
                return PUnknownSource()  #22 (line in Coconut source)


            raise _coconut.NotImplementedError  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #19 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #19 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #19 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
            if not _coconut_match_check_0:  #21 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #21 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #21 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #21 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, PKnownSource):  #21 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, PKnownSource, 'PKnownSource', 1)  #21 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #21 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #21 (line in Coconut source)
                            _coconut_match_set_name_source = _coconut_match_temp_2[0]  #21 (line in Coconut source)
                            if not _coconut_match_kwargs:  #21 (line in Coconut source)
                                _coconut_match_check_0 = True  #21 (line in Coconut source)
                if _coconut_match_check_0:  #21 (line in Coconut source)
                    source = _coconut_match_set_name_source  #21 (line in Coconut source)
                    func = _coconut_match_set_name_func  #21 (line in Coconut source)

                    return PKnownSource(func(source))  #21 (line in Coconut source)

            if not _coconut_match_check_0:  #22 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #22 (line in Coconut source)
                if _coconut_match_args_len == 2:  #22 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #22 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, PUnknownSource):  #22 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, PUnknownSource, 'PUnknownSource', 0)  #22 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #22 (line in Coconut source)
                            if not _coconut_match_kwargs:  #22 (line in Coconut source)
                                _coconut_match_check_0 = True  #22 (line in Coconut source)
                if _coconut_match_check_0:  #22 (line in Coconut source)

                    return PUnknownSource()  #22 (line in Coconut source)



            if _coconut_match_check_0 is False:  #19 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #19 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #9 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_PKnownSource(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __match_args__ = ('source',)  #15 (line in Coconut source)
        def __new__(cls, source: '_coconut_typevar_A_0'):  #15 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def source(self) -> '_coconut_typevar_A_0':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_PKnownSource(_coconut.NamedTuple("PKnownSource", [("source", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class PKnownSource(_coconut_union_PSource[_coconut_typevar_A_0], _coconut_data_fields_PKnownSource[_coconut_typevar_A_0], _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('source',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        source: _coconut_typevar_A_0  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #15 (line in Coconut source)
class PUnknownSource(_coconut_union_PSource[_coconut_typevar_A_0], _coconut.collections.namedtuple("PUnknownSource", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)


if TYPE_CHECKING:  #9 (line in Coconut source)
    PSource: _coconut.typing.TypeAlias = _coconut.typing.Union[PKnownSource[_coconut_typevar_A_0], PUnknownSource[_coconut_typevar_A_0]]  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_PSource.__union_variants__ = (PKnownSource, PUnknownSource)  #9 (line in Coconut source)
    _coconut_union_PSource.__union__ = _coconut_union_PSource  #9 (line in Coconut source)
    PSource = _coconut_union_PSource  #9 (line in Coconut source)

class CabalFileSource(_coconut.NamedTuple("CabalFileSource", [("path", 'str'), ("contents", 'bytes')])):  #25 (line in Coconut source)
    """
    newtype CabalFileSource = PCabalFile (FilePath, ByteString)
    -- a .cabal file; two are equal if their paths are
    """  #29 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('path', 'contents')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        path: str  #25 (line in Coconut source)
        contents: bytes  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, contents,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #31 (line in Coconut source)
        return (_coconut.isinstance)(other, CabalFileSource) and self.path == other.path  #32 (line in Coconut source)


    def __hash__(self) -> int:  #34 (line in Coconut source)
        return hash(self.path)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'contents'))  #34 (line in Coconut source)

class InstalledPackageInfoSource(_coconut.collections.namedtuple("InstalledPackageInfoSource", ())):  #37 (line in Coconut source)
    """
    data InstalledPackageInfoSource = PInstalledPackageInfo
    """  #40 (line in Coconut source)


    #: PInstalledPackageInfo :: InstalledPackageInfoSource
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

PInstalledPackageInfo = InstalledPackageInfoSource()  #44 (line in Coconut source)


def renderCabalFileSource(source: CabalFileSource) -> str:  #47 (line in Coconut source)
    """
    renderCabalFileSource :: CabalFileSource -> String
    """  #50 (line in Coconut source)
    return source.path  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderCabalFileSource)  #47 (line in Coconut source)


def renderInstalledPackageInfoSource(_source: InstalledPackageInfoSource) -> str:  #54 (line in Coconut source)
    """
    renderInstalledPackageInfoSource :: InstalledPackageInfoSource -> String
    """  #57 (line in Coconut source)
    return ""  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderInstalledPackageInfoSource)  #54 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def showPSourceAsFilePath(source: PSource[str]) -> str:  #61 (line in Coconut source)
        """
    showPSourceAsFilePath :: PSource String -> String
    """  #61 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #61 (line in Coconut source)
            if _coconut.isinstance(source, PKnownSource) or _coconut.isinstance(source, PUnknownSource):  #61 (line in Coconut source)
                pass  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(source)  #61 (line in Coconut source)
        if _coconut.isinstance(source, PKnownSource):  #68 (line in Coconut source)
            path = source.source  #68 (line in Coconut source)
            return path  #68 (line in Coconut source)
        if _coconut.isinstance(source, PUnknownSource):  #69 (line in Coconut source)
            return "???"  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('1 source', {"source": 'PSource[str]', "return": 'str'})  #61 (line in Coconut source)
    def showPSourceAsFilePath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """
    showPSourceAsFilePath :: PSource String -> String
    """  #61 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PKnownSource):  #68 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, PKnownSource, 'PKnownSource', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_6[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                path = _coconut_match_set_name_path  #68 (line in Coconut source)

                return path  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, PUnknownSource):  #69 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, PUnknownSource, 'PUnknownSource', 0)  #69 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)

                return "???"  #69 (line in Coconut source)



        if _coconut_match_check_1 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showPSourceAsFilePath', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




__all__ = [  #72 (line in Coconut source)
    "CabalFileSource",  #73 (line in Coconut source)
    "InstalledPackageInfoSource",  #74 (line in Coconut source)
    "PInstalledPackageInfo",  #75 (line in Coconut source)
    "PKnownSource",  #76 (line in Coconut source)
    "PSource",  #77 (line in Coconut source)
    "PUnknownSource",  #78 (line in Coconut source)
    "renderCabalFileSource",  #79 (line in Coconut source)
    "renderInstalledPackageInfoSource",  #80 (line in Coconut source)
    "showPSourceAsFilePath"]  #81 (line in Coconut source)
