#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a2f27c1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/ComponentRequestedSpec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.ComponentRequestedSpec: which components someone wants to
build.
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



from prelude.Distribution.Pretty import prettyShow  #6 (line in Coconut source)
from prelude.Distribution.Types.Component import Component  #7 (line in Coconut source)
from prelude.Distribution.Types.Component import componentBuildable  #7 (line in Coconut source)
from prelude.Distribution.Types.Component import componentName  #7 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CBenchName  #12 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import CTestName  #12 (line in Coconut source)
from prelude.Distribution.Types.ComponentName import ComponentName  #12 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)


@deriving(Read)  #17 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyComponentRequestedSpec'))  #18 (line in Coconut source)
class _coconut_union_AnyComponentRequestedSpec(_coconut.union_base):  #18 (line in Coconut source)
    """
    data ComponentRequestedSpec
        = ComponentRequestedSpec {testsRequested :: Bool, benchmarksRequested :: Bool}
        | OneComponentRequestedSpec ComponentName
        deriving (Eq, Show, Read)
    """  #24 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ComponentRequestedSpec], _coconut.typing.Type[OneComponentRequestedSpec]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyComponentRequestedSpec]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('ComponentRequestedSpec', 'OneComponentRequestedSpec')  #18 (line in Coconut source)
class ComponentRequestedSpec(_coconut_union_AnyComponentRequestedSpec, _coconut.NamedTuple("ComponentRequestedSpec", [("testsRequested", 'bool'), ("benchmarksRequested", 'bool')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('testsRequested', 'benchmarksRequested')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        testsRequested: bool  #26 (line in Coconut source)
        benchmarksRequested: bool  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (testsRequested, benchmarksRequested,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('testsRequested', 'benchmarksRequested'))  #26 (line in Coconut source)
class OneComponentRequestedSpec(_coconut_union_AnyComponentRequestedSpec, _coconut.NamedTuple("OneComponentRequestedSpec", [("name", 'ComponentName')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: ComponentName  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #27 (line in Coconut source)


#: defaultComponentRequestedSpec :: ComponentRequestedSpec
#: -- neither tests nor benchmarks
if TYPE_CHECKING:  #18 (line in Coconut source)
    AnyComponentRequestedSpec: _coconut.typing.TypeAlias = ComponentRequestedSpec | OneComponentRequestedSpec  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_AnyComponentRequestedSpec.__union_variants__ = (ComponentRequestedSpec, OneComponentRequestedSpec)  #18 (line in Coconut source)
    _coconut_union_AnyComponentRequestedSpec.__union__ = _coconut_union_AnyComponentRequestedSpec  #18 (line in Coconut source)
    AnyComponentRequestedSpec = _coconut_union_AnyComponentRequestedSpec  #18 (line in Coconut source)

defaultComponentRequestedSpec: AnyComponentRequestedSpec = ComponentRequestedSpec(  #32 (line in Coconut source)
    False, False)  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


class _coconut_union_ComponentDisabledReason(_coconut.union_base):  #37 (line in Coconut source)
    """
    data ComponentDisabledReason = DisabledComponent | DisabledAllTests
        | DisabledAllBenchmarks | DisabledAllButOne String
    """  #41 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DisabledComponent], _coconut.typing.Type[DisabledAllTests], _coconut.typing.Type[DisabledAllBenchmarks], _coconut.typing.Type[DisabledAllButOne]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ComponentDisabledReason]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('DisabledComponent', 'DisabledAllTests', 'DisabledAllBenchmarks', 'DisabledAllButOne')  #37 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ComponentDisabledReason = _coconut.class_named(_coconut_py_str('ComponentDisabledReason'))(_coconut_union_ComponentDisabledReason)  #37 (line in Coconut source)
class DisabledComponent(_coconut_union_ComponentDisabledReason, _coconut.collections.namedtuple("DisabledComponent", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class DisabledAllTests(_coconut_union_ComponentDisabledReason, _coconut.collections.namedtuple("DisabledAllTests", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class DisabledAllBenchmarks(_coconut_union_ComponentDisabledReason, _coconut.collections.namedtuple("DisabledAllBenchmarks", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class DisabledAllButOne(_coconut_union_ComponentDisabledReason, _coconut.NamedTuple("DisabledAllButOne", [("name", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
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


if TYPE_CHECKING:  #37 (line in Coconut source)
    ComponentDisabledReason: _coconut.typing.TypeAlias = DisabledComponent | DisabledAllTests | DisabledAllBenchmarks | DisabledAllButOne  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_ComponentDisabledReason.__union_variants__ = (DisabledComponent, DisabledAllTests, DisabledAllBenchmarks, DisabledAllButOne)  #37 (line in Coconut source)
    _coconut_union_ComponentDisabledReason.__union__ = _coconut_union_ComponentDisabledReason  #37 (line in Coconut source)
    ComponentDisabledReason = _coconut_union_ComponentDisabledReason  #37 (line in Coconut source)

def componentEnabled(  #49 (line in Coconut source)
    requested: AnyComponentRequestedSpec,  #50 (line in Coconut source)
    component: Component  #51 (line in Coconut source)
    ) -> bool:  #52 (line in Coconut source)
    """
    componentEnabled :: ComponentRequestedSpec -> Component -> Bool
    """  #55 (line in Coconut source)
    return componentDisabledReason(requested, component) == nothing  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentEnabled)  #49 (line in Coconut source)


def componentNameRequested(  #59 (line in Coconut source)
    requested: AnyComponentRequestedSpec,  #60 (line in Coconut source)
    name: ComponentName  #61 (line in Coconut source)
    ) -> bool:  #62 (line in Coconut source)
    """
    componentNameRequested :: ComponentRequestedSpec -> ComponentName -> Bool
    """  #65 (line in Coconut source)
    return _not_requested(requested, name) == nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentNameRequested)  #59 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def componentDisabledReason(  #69 (line in Coconut source)
    requested: AnyComponentRequestedSpec,  #70 (line in Coconut source)
    component: Component  #71 (line in Coconut source)
    ) -> Maybe[ComponentDisabledReason]:  #72 (line in Coconut source)
    """
    componentDisabledReason :: ComponentRequestedSpec -> Component
        -> Maybe ComponentDisabledReason
    """  #76 (line in Coconut source)
    if componentBuildable(component):  #79 (line in Coconut source)
        return _coconut_tail_call_of(_not_requested)(requested, componentName(component))  #78 (line in Coconut source)
    return _coconut_tail_call_of(Just)(DisabledComponent())  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(componentDisabledReason)  #69 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _not_requested(requested: AnyComponentRequestedSpec, name: ComponentName) -> Maybe[ComponentDisabledReason]:  #84 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CTestName, 'CTestName', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CBenchName, 'CBenchName', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        if _coconut.isinstance(requested, ComponentRequestedSpec) and _coconut.isinstance(requested.testsRequested, _coconut.bool) and requested.testsRequested is False and _coconut.isinstance(name, CTestName):  #89 (line in Coconut source)
            return Just(DisabledAllTests())  #89 (line in Coconut source)
        if _coconut.isinstance(requested, ComponentRequestedSpec) and _coconut.isinstance(requested.benchmarksRequested, _coconut.bool) and requested.benchmarksRequested is False and _coconut.isinstance(name, CBenchName):  #90 (line in Coconut source)
            return Just(  #90 (line in Coconut source)
                DisabledAllBenchmarks())  #91 (line in Coconut source)
        if _coconut.isinstance(requested, ComponentRequestedSpec):  #93 (line in Coconut source)
            return nothing  #93 (line in Coconut source)
        if _coconut.isinstance(requested, OneComponentRequestedSpec):  #94 (line in Coconut source)
            one = requested.name  #95 (line in Coconut source)
            return (nothing if one == name else Just(DisabledAllButOne(prettyShow(one))))  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 requested, name', {"requested": 'AnyComponentRequestedSpec', "name": 'ComponentName', "return": 'Maybe[ComponentDisabledReason]'})  #84 (line in Coconut source)
    def _not_requested(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if not TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ComponentRequestedSpec)) if _coconut_match_args_len == 2 else False  #89 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #89 (line in Coconut source)
                if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #89 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, ComponentRequestedSpec))) and (_coconut.isinstance(_coconut_match_temp_1, CTestName if TYPE_CHECKING or _coconut_type(CTestName) is _coconut_type else _coconut_checkable(CTestName))):  #89 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, ComponentRequestedSpec, 'ComponentRequestedSpec', 2)  #89 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_1, CTestName, 'CTestName', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[0] == False) and (_coconut_match_temp_3 is not None):  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_0 = True  #89 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #89 (line in Coconut source)
                            _coconut_match_check_0 = None  #89 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, CTestName, 'CTestName', 1, ())  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(DisabledAllTests())  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, ComponentRequestedSpec))) and (_coconut.isinstance(_coconut_match_temp_5, CBenchName if TYPE_CHECKING or _coconut_type(CBenchName) is _coconut_type else _coconut_checkable(CBenchName))):  #90 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, ComponentRequestedSpec, 'ComponentRequestedSpec', 2)  #90 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, CBenchName, 'CBenchName', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[1] == False) and (_coconut_match_temp_7 is not None):  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #90 (line in Coconut source)
                            _coconut_match_check_0 = None  #90 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, CBenchName, 'CBenchName', 1, ())  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #90 (line in Coconut source)
                        DisabledAllBenchmarks())  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, ComponentRequestedSpec)):  #93 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, ComponentRequestedSpec, 'ComponentRequestedSpec', 2)  #93 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)

                    return nothing  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OneComponentRequestedSpec):  #94 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, OneComponentRequestedSpec, 'OneComponentRequestedSpec', 1)  #94 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_11  #94 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_one = _coconut_match_temp_12[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                one = _coconut_match_set_name_one  #94 (line in Coconut source)
                name = _coconut_match_set_name_name  #94 (line in Coconut source)

                if one == name:  #95 (line in Coconut source)
                    return nothing  #95 (line in Coconut source)
                return _coconut_tail_call_of(Just)(DisabledAllButOne(prettyShow(one)))  #95 (line in Coconut source)



        if not _coconut_match_check_0:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _not_requested', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #84 (line in Coconut source)




__all__ = [  #99 (line in Coconut source)
    "AnyComponentRequestedSpec",  #100 (line in Coconut source)
    "ComponentDisabledReason",  #101 (line in Coconut source)
    "componentDisabledReason",  #102 (line in Coconut source)
    "componentEnabled",  #103 (line in Coconut source)
    "componentNameRequested",  #104 (line in Coconut source)
    "ComponentRequestedSpec",  #105 (line in Coconut source)
    "defaultComponentRequestedSpec",  #106 (line in Coconut source)
    "DisabledAllBenchmarks",  #107 (line in Coconut source)
    "DisabledAllButOne",  #108 (line in Coconut source)
    "DisabledAllTests",  #109 (line in Coconut source)
    "DisabledComponent",  #110 (line in Coconut source)
    "OneComponentRequestedSpec"]  #111 (line in Coconut source)
