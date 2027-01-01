#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52076b61

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_servant_docs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Servant.Docs (the servant-docs package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

from prelude import instance  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import mappend  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude.Network.HTTP.Types import GET  #6 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Servant")  # NOQA (all of it is tested)  #7 (line in Coconut source)
from prelude.Servant import *  # NOQA (all of it is tested)  #7 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #7 (line in Coconut source)
import prelude.Servant.Docs as D  #8 (line in Coconut source)
from prelude.Servant.Docs import DocCapture  #9 (line in Coconut source)
from prelude.Servant.Docs import DocIntro  #9 (line in Coconut source)
from prelude.Servant.Docs import DocNote  #9 (line in Coconut source)
from prelude.Servant.Docs import DocQueryParam  #9 (line in Coconut source)
from prelude.Servant.Docs import docs  #9 (line in Coconut source)
from prelude.Servant.Docs import markdown  #9 (line in Coconut source)
from prelude.Servant.Docs import samples  #9 (line in Coconut source)
from prelude.Servant.Docs import singleSample  #9 (line in Coconut source)
from prelude.Servant.Docs import toSample  #9 (line in Coconut source)
from prelude.Servant.Docs import toSamples  #9 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)


class _coconut_union_TT(_coconut.union_base):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TT1], _coconut.typing.Type[TT2]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TT]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('TT1', 'TT2')  #24 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    def __toSamples__() -> T.Any:  #30 (line in Coconut source)
        return [("eins", TT1()), ("zwei", TT2())]  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TT = _coconut.class_named(_coconut_py_str('TT'))(_coconut_union_TT)  #24 (line in Coconut source)
class TT1(_coconut_union_TT, _coconut.collections.namedtuple("TT1", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class TT2(_coconut_union_TT, _coconut.collections.namedtuple("TT2", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    TT: _coconut.typing.TypeAlias = TT1 | TT2  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_TT.__union_variants__ = (TT1, TT2)  #24 (line in Coconut source)
    _coconut_union_TT.__union__ = _coconut_union_TT  #24 (line in Coconut source)
    TT = _coconut_union_TT  #24 (line in Coconut source)

class _coconut_union_UT(_coconut.union_base):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UT1], _coconut.typing.Type[UT2]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UT]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('UT1', 'UT2')  #33 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __toSamples__() -> T.Any:  #39 (line in Coconut source)
        return [("yks", UT1()), ("kaks", UT2())]  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UT = _coconut.class_named(_coconut_py_str('UT'))(_coconut_union_UT)  #33 (line in Coconut source)
class UT1(_coconut_union_UT, _coconut.collections.namedtuple("UT1", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class UT2(_coconut_union_UT, _coconut.collections.namedtuple("UT2", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    UT: _coconut.typing.TypeAlias = UT1 | UT2  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_UT.__union_variants__ = (UT1, UT2)  #33 (line in Coconut source)
    _coconut_union_UT.__union__ = _coconut_union_UT  #33 (line in Coconut source)
    UT = _coconut_union_UT  #33 (line in Coconut source)

class Num(_coconut.NamedTuple("Num", [("value", 'int')])):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('value',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        value: int  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @staticmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __toSamples__() -> T.Any:  #44 (line in Coconut source)
        return _coconut_tail_call_of(singleSample)(Num(17))  #44 (line in Coconut source)


    def __toJSON__(self) -> int:  #46 (line in Coconut source)
        return self.value  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __toHeader__(self) -> bytes:  #48 (line in Coconut source)
        return _coconut_tail_call_of(str(self.value).encode)()  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #48 (line in Coconut source)

class Greet(_coconut.NamedTuple("Greet", [("msg", 'str')])):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('msg',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        msg: str  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @staticmethod  #52 (line in Coconut source)
    def __toSamples__() -> T.Any:  #53 (line in Coconut source)
        return [("If you use ?capital=true", Greet("HELLO, HASKELLER")),  #54 (line in Coconut source)
            ("If you use ?capital=false", Greet("Hello, haskeller"))]  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #53 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.typing.Tuple['_coconut_typevar_A_0', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('first', 'second')  #59 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_0', second: 'bool'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_0':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def second(self) -> 'bool':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.NamedTuple("Pair", [("first", '_coconut_typevar_A_0'), ("second", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class Pair(_coconut_data_fields_Pair[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('first', 'second')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        first: _coconut_typevar_A_0  #59 (line in Coconut source)
        second: bool  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #59 (line in Coconut source)


class _coconut_union_Tree(_coconut.union_base):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Leaf], _coconut.typing.Type[Node]], ...]]'  #62 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree]]'  #62 (line in Coconut source)
    else:  #62 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Node')  #62 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tree = _coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #62 (line in Coconut source)
class Leaf(_coconut_union_Tree, _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class Node(_coconut_union_Tree, _coconut.NamedTuple("Node", [("left", 'Tree'), ("right", 'Tree')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('left', 'right')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        left: Tree  #64 (line in Coconut source)
        right: Tree  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #64 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    Tree: _coconut.typing.TypeAlias = Leaf | Node  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Node)  #62 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #62 (line in Coconut source)
    Tree = _coconut_union_Tree  #62 (line in Coconut source)

class PlainGreet(Accept):  #67 (line in Coconut source)
    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def contentTypes():  #69 (line in Coconut source)
        return _coconut_tail_call_of(PlainText.contentTypes)()  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def mimeRender(x: Greet) -> bytes:  #72 (line in Coconut source)
        return f'"{x.msg}"'.encode()  #72 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #72 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #72 (line in Coconut source)

hello = (  #75 (line in Coconut source)
    "hello"  #76 (line in Coconut source)
    / Capture("name", str)  #77 (line in Coconut source)
    / Header("X-Num-Fairies", Num)  #78 (line in Coconut source)
    / QueryParam("capital", bool)  #79 (line in Coconut source)
    / Get([JSON, PlainGreet], Greet))  #80 (line in Coconut source)
greet = (  #82 (line in Coconut source)
    "greet"  #83 (line in Coconut source)
    / ReqBody([JSON,], Greet)  #84 (line in Coconut source)
    / Post([JSON,], WithHeaders([Header("X-Example", Num),], Greet)))  #85 (line in Coconut source)
delete = "greet" / Capture("greetid", str) / Delete([JSON,], NoContent)  #87 (line in Coconut source)
api = hello | greet | delete  #88 (line in Coconut source)


def test_samples() -> None:  #91 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[TT, UT])  #92 (line in Coconut source)
    assert toSample(_coconut.Annotated['(_coconut.tuple[TT, UT])', _coconut_type_expr_0]) == Just((TT1(), UT1()))  #92 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[TT, UT, UT])  #93 (line in Coconut source)
    assert toSamples(_coconut.Annotated['(_coconut.tuple[TT, UT, UT])', _coconut_type_expr_1]) == [  #93 (line in Coconut source)
        ("eins, yks, yks", (TT1(), UT1(), UT1())),  #94 (line in Coconut source)
        ("eins, yks, kaks", (TT1(), UT1(), UT2())),  #95 (line in Coconut source)
        ("zwei, yks, yks", (TT2(), UT1(), UT1())),  #96 (line in Coconut source)
        ("eins, kaks, yks", (TT1(), UT2(), UT1())),  #97 (line in Coconut source)
        ("zwei, yks, kaks", (TT2(), UT1(), UT2())),  #98 (line in Coconut source)
        ("eins, kaks, kaks", (TT1(), UT2(), UT2())),  #99 (line in Coconut source)
        ("zwei, kaks, yks", (TT2(), UT2(), UT1())),  #100 (line in Coconut source)
        ("zwei, kaks, kaks", (TT2(), UT2(), UT2()))]  #101 (line in Coconut source)
    assert [x for _, x in toSamples(Pair[Num])] == [  #103 (line in Coconut source)
        Pair(Num(17), False), Pair(Num(17), True)]  #104 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Num]  #106 (line in Coconut source)
    assert (  #106 (line in Coconut source)
        Just(Num(17)) in [x for _, x in toSamples(Maybe[Num])]  #107 (line in Coconut source)
        and toSamples(_coconut.Annotated['_coconut.typing.Sequence[Num]', _coconut_type_expr_2]) == [("", [Num(17),]),])  #108 (line in Coconut source)
    assert ("", Node(Leaf(), Leaf())) in toSamples(Tree)  #110 (line in Coconut source)
    assert "ToSample" in str(raised(lambda: toSamples(T.Dict[str, str])))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_samples)  #91 (line in Coconut source)


def test_instances() -> None:  #114 (line in Coconut source)
    class Outside(_coconut.NamedTuple("Outside", [("x", 'str')])):  #115 (line in Coconut source)
        __slots__ = ()  #115 (line in Coconut source)
        _coconut_is_data = True  #115 (line in Coconut source)
        __match_args__ = ('x',)  #115 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
        def __eq__(self, other):  #115 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
        def __hash__(self):  #115 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
        if not TYPE_CHECKING:  #115 (line in Coconut source)
            x: str  #115 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('x',))  #115 (line in Coconut source)

    @instance(Outside)  #117 (line in Coconut source)
    class _OutsideSamples():  #118 (line in Coconut source)
        @staticmethod  #119 (line in Coconut source)
        @_coconut_tco  #120 (line in Coconut source)
        def __toSamples__() -> T.Any:  #120 (line in Coconut source)
            return _coconut_tail_call_of(samples)([Outside("a"), Outside("b")])  #120 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T})  #120 (line in Coconut source)

    assert toSamples(Outside) == [("", Outside("a")), ("", Outside("b"))]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_instances)  #114 (line in Coconut source)


def test_markdown() -> None:  #125 (line in Coconut source)
    options = D.defaultDocOptions._replace(described=[(  #126 (line in Coconut source)
            Capture_([Lenient,], "name", str),  #128 (line in Coconut source)
            DocCapture("name", "name of the person to greet")), (  #129 (line in Coconut source)
            QueryParam("capital", bool),  #132 (line in Coconut source)
            DocQueryParam("capital", ["true", "false"], "whether to shout"))])  #133 (line in Coconut source)
    extra = D.extraInfo(  #136 (line in Coconut source)
        delete,  #137 (line in Coconut source)
        D.defAction._replace(  #138 (line in Coconut source)
            notes=[DocNote("Title", ["This is some text", "and more"]),]))  #139 (line in Coconut source)
    given = D.docsWith(  #142 (line in Coconut source)
        options, [DocIntro("Introduction", ["Hello there.", "Well."]),], extra, api)  #143 (line in Coconut source)
    assert D.markdownWith(D.defRenderingOptions._replace(renderCurlBasePath=Just("http://localhost:80")), given) == '''\
## Introduction

Hello there.

Well.

## POST /greet

### Request:

- Supported content types are:

    - `application/json;charset=utf-8`
    - `application/json`

- If you use ?capital=true (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"HELLO, HASKELLER"}
```

- If you use ?capital=false (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"Hello, haskeller"}
```

### Response:

- Status code 200
- Headers: [("X-Example","17")]

- Supported content types are:

    - `application/json;charset=utf-8`
    - `application/json`

- If you use ?capital=true (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"HELLO, HASKELLER"}
```

- If you use ?capital=false (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"Hello, haskeller"}
```

### Sample Request:

```bash
curl -XPOST \\
  -H "Content-Type: application/json;charset=utf-8" \\
  -d "{\\"msg\\":\\"HELLO, HASKELLER\\"}" \\
  http://localhost:80/greet
```

## DELETE /greet/:greetid

### Title

This is some text

and more

### Captures:

- *greetid*: str

### Response:

- Status code 200
- Headers: []

- Supported content types are:

    - `application/json;charset=utf-8`
    - `application/json`

- Example (`application/json;charset=utf-8`, `application/json`):

```json

```

### Sample Request:

```bash
curl -XDELETE \\
  http://localhost:80/greet/:greetid
```

## GET /hello/:name

### Captures:

- *name*: name of the person to greet

### Headers:

- This endpoint is sensitive to the value of the **X-Num-Fairies** HTTP header.

### GET Parameters:

- capital
     - **Values**: *true, false*
     - **Description**: whether to shout


### Response:

- Status code 200
- Headers: []

- Supported content types are:

    - `application/json;charset=utf-8`
    - `application/json`
    - `text/plain;charset=utf-8`

- If you use ?capital=true (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"HELLO, HASKELLER"}
```

- If you use ?capital=true (`text/plain;charset=utf-8`):

```
"HELLO, HASKELLER"
```

- If you use ?capital=false (`application/json;charset=utf-8`, `application/json`):

```json
{"msg":"Hello, haskeller"}
```

### Sample Request:

```bash
curl -XGET \\
  -H "X-Num-Fairies: 17" \\
  http://localhost:80/hello/:name
```

'''  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_markdown)  #125 (line in Coconut source)


def test_every_part() -> None:  #296 (line in Coconut source)
    parts = {  #297 (line in Coconut source)
        "all": CaptureAll("foo", int) / Get([JSON,], NoContent),  #298 (line in Coconut source)
        "flag": QueryFlag("foo") / Get([JSON,], NoContent),  #299 (line in Coconut source)
        "params": QueryParams("foo", int) / Get([JSON,], NoContent),  #300 (line in Coconut source)
        "fragment": Fragment(int) / Get([JSON,], NoContent),  #301 (line in Coconut source)
        "summary": Summary("what it's for") / PostNoContent,  #302 (line in Coconut source)
        "raw": Raw(),  #303 (line in Coconut source)
        "none": EmptyAPI(),  #304 (line in Coconut source)
        "auth": BasicAuth("the realm", Num) / GetNoContent,  #305 (line in Coconut source)
        "protect": AuthProtect("cookie", Num) / GetNoContent,  #306 (line in Coconut source)
        "address": RemoteHost() / IsSecure() / GetNoContent,  #307 (line in Coconut source)
        "stream": StreamBody(NewlineFraming, JSON, Num) / StreamGet(  #308 (line in Coconut source)
            NewlineFraming, JSON, Num),  #309 (line in Coconut source)
        "union": UVerb(GET(), [JSON,], {200: Num, 404: Greet}),  #311 (line in Coconut source)
        "unknown": Header("X-None", complex) / GetNoContent}  #312 (line in Coconut source)
    # (each is a part of the documentation of all of them)
    found = {name: markdown(docs(name / part)) for name, part in parts.items()}  #315 (line in Coconut source)
    whole = markdown(docs(reduce((_coconut.operator.or_), [name / part for name, part in parts.items()])))  #316 (line in Coconut source)
    assert found["none"] == "" and all((one in whole for one in found.values()))  #317 (line in Coconut source)
    assert "## GET /all/:foo\n" in found["all"] and "- *foo*: int" in found["all"]  #318 (line in Coconut source)
    assert "This parameter is a **flag**" in found["flag"] and "**Values**" not in found[  #319 (line in Coconut source)
        "flag"]  #320 (line in Coconut source)
    assert "This parameter is a **list**. All GET parameters with the name foo[] will" in found["params"], TYPE_CHECKING or _coconut_assert_msg('"This parameter is a **list**. All GET parameters with the name foo[] will" in found["params"]', 'found["params"]', found["params"])  #322 (line in Coconut source)
    assert "### Fragment:\n\n- *fragment*: int" in found["fragment"], TYPE_CHECKING or _coconut_assert_msg('"### Fragment:\\n\\n- *fragment*: int" in found["fragment"]', 'found["fragment"]', found["fragment"])  #326 (line in Coconut source)
    assert (  #327 (line in Coconut source)
        found["summary"].startswith("## POST /summary\n\n### what it's for\n\n")  #328 (line in Coconut source)
        and "Status code 204" in found["summary"])  #329 (line in Coconut source)
    assert "Status code 200" in found["raw"] and "- No response body" in found["raw"]  #331 (line in Coconut source)
    assert (  #332 (line in Coconut source)
        "### Authentication\n\nHTTP basic authentication, for the realm.\n"  #333 (line in Coconut source)
        in found["auth"]  #334 (line in Coconut source)
        and "cookie" in found["protect"])  #335 (line in Coconut source)
    assert "### Request:" in found["stream"] and "- No response body" in found["stream"]  #337 (line in Coconut source)
    assert "### Status code 404" in found["union"] and "```json\n17\n```" in found[  #338 (line in Coconut source)
        "union"]  #339 (line in Coconut source)
    assert "HTTP header" in found["unknown"], TYPE_CHECKING or _coconut_assert_msg('"HTTP header" in found["unknown"]', 'found["unknown"]', found["unknown"])  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_every_part)  #296 (line in Coconut source)


def test_options_and_api() -> None:  #344 (line in Coconut source)
    first = D.RenderingOptions(D.FirstContentType(), D.FirstContentType(), Just("Notes"))  #345 (line in Coconut source)
    shown = D.markdownWith(first, docs(Summary("Hello") / hello))  #346 (line in Coconut source)
    assert (  #347 (line in Coconut source)
        "- If you use ?capital=true (`application/json;charset=utf-8`):" in shown  #348 (line in Coconut source)
        and "### Notes\n\n#### Hello" in shown)  #349 (line in Coconut source)
    # (routes that are at the same place are described together)
    both = docs("same" / Get([JSON,], Greet) | "same" / Get([PlainGreet,], Greet))  #352 (line in Coconut source)
    assert (  #353 (line in Coconut source)
        [*both.apiEndpoints,] == [D.Endpoint(("same",), b"GET"),]  #354 (line in Coconut source)
        and "text/plain" in markdown(both))  #355 (line in Coconut source)
    assert (  #357 (line in Coconut source)
        docs(api) == reduce(mappend, map(docs, [hello, greet, delete]))  #358 (line in Coconut source)
        and mappend(D.emptyAPI, both) == both)  #359 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        repr(D.Endpoint(("a", ":b"), b"PUT")) == '"PUT" /a/:b'  #362 (line in Coconut source)
        and repr(D.defEndpoint) == '"GET" /')  #363 (line in Coconut source)
    assert (  #365 (line in Coconut source)
        len(  #366 (line in Coconut source)
            D.docsWithOptions(greet, D.DocOptions(1))  #367 (line in Coconut source)
            .apiEndpoints[D.Endpoint(("greet",), b"POST")]  #368 (line in Coconut source)
            .rqbody)  #369 (line in Coconut source)
        == 1)  #371 (line in Coconut source)
    assert '{\n    "msg": "HELLO, HASKELLER"\n}' in markdown(docs(D.pretty(greet)))  #373 (line in Coconut source)
    assert "isn't in the API" in str(  #374 (line in Coconut source)
        raised(  #375 (line in Coconut source)
            lambda: D.docsWith(  #376 (line in Coconut source)
                D.defaultDocOptions, [], D.extraInfo(greet, D.defAction), hello)))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options_and_api)  #344 (line in Coconut source)


def test_ones_own_parts() -> None:  #383 (line in Coconut source)
    class Versioned(Combinator[T.Tuple[()], T.Tuple[()]]):  #384 (line in Coconut source)
        serverArgs = 0  #385 (line in Coconut source)
        clientArgs = 0  #386 (line in Coconut source)

        def __docsFor__(  #388 (line in Coconut source)
            self,  #389 (line in Coconut source)
            endpoint: D.Endpoint,  #390 (line in Coconut source)
            action: D.Action,  #391 (line in Coconut source)
            _: D.DocOptions) -> (  #392 (line in Coconut source)
            _coconut.typing.Tuple[D.Endpoint, D.Action]):  #393 (line in Coconut source)
            return (endpoint._replace(path=("v1", *endpoint.path)),  #394 (line in Coconut source)
                action._replace(notes=[DocNote("Versioned", []),]))  #395 (line in Coconut source)


        if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #388 (line in Coconut source)
            _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"D": lambda: D, "_coconut": lambda: _coconut})  #388 (line in Coconut source)

    shown = markdown(docs(Versioned() / "a" / GetNoContent))  #398 (line in Coconut source)
    assert shown.startswith("## GET /v1/a\n\n### Versioned\n")  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ones_own_parts)  #383 (line in Coconut source)
