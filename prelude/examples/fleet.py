#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f5efd9c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/examples/fleet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turns a description of some services, written in Dhall, into a compose file:

    python -m prelude.examples.fleet type                       # the type that a description has to have
    python -m prelude.examples.fleet Production fleet.dhall     # YAML for docker compose

A description is a function, from which environment it's for to a list of
Services, and Dhall checks it against their types before anything is run:

    let Image = < Built : { directory : Text } | Tagged : { name : Text, tag : Text } >

    in  \\(env : < Production | Staging >) ->
          [ { name = "web"
            , image = Image.Tagged { name = "nginx", tag = "1.27" }
            , replicas = merge { Production = 3, Staging = 1 } env
            , port = Some 80
            , variables = toMap { MODE = showConstructor env }
            , needs = [] : List Text
            }
          ]
"""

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



import sys  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #26 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #26 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #26 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #27 (line in Coconut source)
from prelude.Control.Exception import catch  #28 (line in Coconut source)
from prelude.Data.List import nub  #29 (line in Coconut source)
import prelude.Data.Yaml as Yaml  #30 (line in Coconut source)
from prelude.Dhall import auto  #31 (line in Coconut source)
from prelude.Dhall import inputFile  #31 (line in Coconut source)
from prelude.Dhall.Pretty import pretty  #32 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #33 (line in Coconut source)
from prelude.System.Exit import die  #34 (line in Coconut source)
from prelude.Text.Read import readMaybe  #35 (line in Coconut source)
from prelude.util import deriving  #36 (line in Coconut source)


@deriving(Read)  #39 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Environment'))  #40 (line in Coconut source)
class _coconut_union_Environment(_coconut.union_base):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Production], _coconut.typing.Type[Staging]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Environment]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Production', 'Staging')  #40 (line in Coconut source)
class Production(_coconut_union_Environment, _coconut.collections.namedtuple("Production", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class Staging(_coconut_union_Environment, _coconut.collections.namedtuple("Staging", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)



if TYPE_CHECKING:  #40 (line in Coconut source)
    Environment: _coconut.typing.TypeAlias = Production | Staging  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_Environment.__union_variants__ = (Production, Staging)  #40 (line in Coconut source)
    _coconut_union_Environment.__union__ = _coconut_union_Environment  #40 (line in Coconut source)
    Environment = _coconut_union_Environment  #40 (line in Coconut source)

class _coconut_union_Image(_coconut.union_base):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Built], _coconut.typing.Type[Tagged]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Image]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Built', 'Tagged')  #45 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Image = _coconut.class_named(_coconut_py_str('Image'))(_coconut_union_Image)  #45 (line in Coconut source)
class Built(_coconut_union_Image, _coconut.NamedTuple("Built", [("directory", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('directory',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        directory: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directory,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directory',))  #46 (line in Coconut source)
class Tagged(_coconut_union_Image, _coconut.NamedTuple("Tagged", [("name", 'str'), ("tag", 'str')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('name', 'tag')  #47 (line in Coconut source)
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
        tag: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, tag,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'tag'))  #47 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    Image: _coconut.typing.TypeAlias = Built | Tagged  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Image.__union_variants__ = (Built, Tagged)  #45 (line in Coconut source)
    _coconut_union_Image.__union__ = _coconut_union_Image  #45 (line in Coconut source)
    Image = _coconut_union_Image  #45 (line in Coconut source)

class Service(_coconut.NamedTuple("Service", [("name", 'str'), ("image", 'Image'), ("replicas", 'Natural'), ("port", '_coconut.typing.Optional[int]'), ("variables", 'dict[str, str]'), ("needs", 'list[str]')])):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('name', 'image', 'replicas', 'port', 'variables', 'needs')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        name: str  #50 (line in Coconut source)
        image: Image  #50 (line in Coconut source)
        replicas: Natural  #50 (line in Coconut source)
        port: _coconut.typing.Optional[int]  #50 (line in Coconut source)
        variables: dict[str, str]  #50 (line in Coconut source)
        needs: list[str]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, image, replicas, port, variables, needs,) = _coconut.data_field_getters(6)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'image', 'replicas', 'port', 'variables', 'needs'))  #50 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    Fleet = _coconut.TypeAliasType("Fleet", '_coconut.typing.Callable[[Environment], list[Service]]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    Fleet = _coconut_type_alias('Fleet', '_coconut.typing.Callable[[Environment], list[Service]]', _coconut.globals())  #60 (line in Coconut source)



def problems(services: _coconut.typing.Sequence[Service]) -> T.List[str]:  #63 (line in Coconut source)
    """What's wrong with some services that their types don't rule out."""  #64 (line in Coconut source)
    _coconut_where_names_0 = [s.name for s in services]  #78 (line in Coconut source)


    return [*(  #65 (line in Coconut source)
            f"there's more than one {name}"  #67 (line in Coconut source)
            for name in nub(_coconut_where_names_0) if  #68 (line in Coconut source)
            _coconut_where_names_0.count(name) > 1), *(  #69 (line in Coconut source)
            f"{s.name} needs {need}, which isn't there"  #72 (line in Coconut source)
            for s in services  #73 (line in Coconut source)
            for need in s.needs  #74 (line in Coconut source)
            if need not in _coconut_where_names_0)]  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(problems)  #63 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    def source(image: Image) -> dict[str, str]:  #81 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #81 (line in Coconut source)
            if _coconut.isinstance(image, Built) or _coconut.isinstance(image, Tagged):  #81 (line in Coconut source)
                pass  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(image)  #81 (line in Coconut source)
        if _coconut.isinstance(image, Built):  #83 (line in Coconut source)
            directory = image.directory  #83 (line in Coconut source)
            return {"build": directory}  #83 (line in Coconut source)
        if _coconut.isinstance(image, Tagged):  #84 (line in Coconut source)
            name = image.name  #84 (line in Coconut source)
            tag = image.tag  #84 (line in Coconut source)
            return {"image": f"{name}:{tag}"}  #84 (line in Coconut source)


        raise _coconut.NotImplementedError  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_match_params('1 image', {"image": 'Image', "return": 'dict[str, str]'})  #81 (line in Coconut source)
    def source(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Built if TYPE_CHECKING or _coconut_type(Built) is _coconut_type else _coconut_checkable(Built)):  #83 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Built and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Built, 'Built', 1)  #83 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_directory = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                directory = _coconut_match_set_name_directory  #83 (line in Coconut source)

                return {"build": directory}  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Tagged if TYPE_CHECKING or _coconut_type(Tagged) is _coconut_type else _coconut_checkable(Tagged)):  #84 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Tagged and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Tagged, 'Tagged', 2)  #84 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_3[1]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                name = _coconut_match_set_name_name  #84 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #84 (line in Coconut source)

                return {"image": f"{name}:{tag}"}  #84 (line in Coconut source)



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def source', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




def described(s: Service) -> dict[str, T.Any]:  #87 (line in Coconut source)
    """A service as compose has it, without what's empty."""  #88 (line in Coconut source)
    return {key: x for key, x in {  #89 (line in Coconut source)
        **source(s.image),  #90 (line in Coconut source)
        "deploy": {"replicas": int(s.replicas)},  #91 (line in Coconut source)
        "expose": [s.port,] if s.port is not None else [],  #92 (line in Coconut source)
        "environment": s.variables,  #93 (line in Coconut source)
        "depends_on": s.needs  #94 (line in Coconut source)
        }.items() if x}  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(described)  #87 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def compose(services: _coconut.typing.Sequence[Service]) -> str:  #98 (line in Coconut source)
    return _coconut_tail_call_of(Yaml.encode({"services": {s.name: described(s) for s in services}}).decode)()  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #98 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def main(args: _coconut.typing.Sequence[str]) -> IO[Unit]:  #102 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #104 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #104 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            assert _coconut_case_item_0 == "type"  #104 (line in Coconut source)
            _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Fleet  #104 (line in Coconut source)
            return putStrLn(pretty(auto(_coconut.Annotated['Fleet', _coconut_type_expr_0]).expected))  #104 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #105 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2:  #105 (line in Coconut source)
            name = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
            path = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)
            _coconut_case_match_to_0 = readMaybe(name, Environment)  #106 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
                _coconut_match_set_name_env = _coconut.unmatched  #107 (line in Coconut source)
                env = _coconut.unmatched  #107 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #107 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #107 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_temp_4[0]  #107 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_case_match_check_0:  #107 (line in Coconut source)
                env = _coconut_match_set_name_env  #107 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
                _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Fleet  #108 (line in Coconut source)
                return catch((_coconut_op_U3e_U3e_U3e_U3d)(  #107 (line in Coconut source)
                    inputFile(_coconut.Annotated['Fleet', _coconut_type_expr_1], path), (lambda fleet: report(fleet(env)))),  #108 (line in Coconut source)
                    _coconut_base_compose(str, (die, 0, False)))  #109 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #111 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                    return usage  #111 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #106 (line in Coconut source)
                        _coconut.match_already_handled()  #106 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #106 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #106 (line in Coconut source)

            raise _coconut_MatchError('match readMaybe(name, Environment):', _coconut_case_match_to_0)  #106 (line in Coconut source)

        return usage  #112 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": '_coconut.typing.Sequence[str]', "return": 'IO[Unit]'})  #102 (line in Coconut source)
    def main(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if not TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1) and (_coconut_match_temp_6[0] == "type"):  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(["type"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Fleet  #104 (line in Coconut source)
                    return _coconut_tail_call_of(putStrLn)(pretty(auto(_coconut.Annotated['Fleet', _coconut_type_expr_0]).expected))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #105 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_7[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    name = _coconut_match_set_name_name  #105 (line in Coconut source)
                    path = _coconut_match_set_name_path  #105 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #105 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name, path])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #105 (line in Coconut source)

                    _coconut_case_match_to_0 = readMaybe(name, Environment)  #106 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
                    if TYPE_CHECKING:  #107 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut.unmatched  #107 (line in Coconut source)
                        env = _coconut.unmatched  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #107 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_env = _coconut_match_temp_4[0]  #107 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #107 (line in Coconut source)
                    if _coconut_case_match_check_0:  #107 (line in Coconut source)
                        env = _coconut_match_set_name_env  #107 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
                        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and Fleet  #108 (line in Coconut source)
                        return _coconut_tail_call_of(catch)((_coconut_op_U3e_U3e_U3e_U3d)(  #107 (line in Coconut source)
                            inputFile(_coconut.Annotated['Fleet', _coconut_type_expr_1], path), (lambda fleet: report(fleet(env)))),  #108 (line in Coconut source)
                            _coconut_base_compose(str, (die, 0, False)))  #109 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
                        if TYPE_CHECKING:  #111 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #111 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                            return usage  #111 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
                        if TYPE_CHECKING:  #106 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #106 (line in Coconut source)
                                _coconut.match_already_handled()  #106 (line in Coconut source)
                            else:  #106 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #106 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #106 (line in Coconut source)

                    raise _coconut_MatchError('match readMaybe(name, Environment):', _coconut_case_match_to_0)  #106 (line in Coconut source)


        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)

                return usage  #112 (line in Coconut source)



        if _coconut_match_check_1 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def main', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




usage: IO[Unit] = die("usage: fleet type | fleet Production FILE | fleet Staging FILE")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def report(services: _coconut.typing.Sequence[Service]) -> IO[Unit]:  #118 (line in Coconut source)
    _coconut_where_wrong_0 = problems(services)  #120 (line in Coconut source)


    if _coconut_where_wrong_0:  #119 (line in Coconut source)
        return _coconut_tail_call_of(die)("\n".join(_coconut_where_wrong_0))  #119 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(compose(services))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #118 (line in Coconut source)


if __name__ == "__main__":  #123 (line in Coconut source)
    unIO(main(sys.argv[1:]))  #124 (line in Coconut source)
